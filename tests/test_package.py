"""Packaging checks for source validation, standalone skills and committed zips."""
import ast
import importlib.util
import io
import json
import os
import re
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("package", ROOT / "tools" / "package.py")
pkg = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pkg)


class PackageTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.skills = pkg.skill_dirs()
        cls.files = pkg.plugin_files(cls.skills)

    def test_check_command(self):
        result = subprocess.run([sys.executable, str(ROOT / "tools" / "package.py"), "--check"],
                                capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("committed output is current", result.stdout)

    def test_validation(self):
        self.assertEqual(pkg.collect_errors(self.skills, self.files), [])

    def test_generated_frontmatter_uses_only_agent_skill_spec_keys(self):
        extra = {}
        for skill in self.skills:
            text = (ROOT / "plugins" / "unknowns" / "skills" / skill.name / "SKILL.md").read_text(encoding="utf-8")
            fields = pkg.frontmatter(text)[0]
            if set(fields) - pkg.ALLOWED_KEYS:
                extra[skill.name] = sorted(set(fields) - pkg.ALLOWED_KEYS)
        # Only the Claude Code keys of claude-code/skill-frontmatter.json go beyond the spec.
        self.assertEqual(extra, {name: sorted(keys) for name, keys in pkg.claude_code_frontmatter().items()})

    def test_claude_code_frontmatter_rejects_bad_entries(self):
        from unittest import mock
        files = {"skills/x/SKILL.md": b"---\nname: x\ndescription: d\ndisable-model-invocation: true\n---\nbody\n"}
        with mock.patch.object(pkg, "claude_code_frontmatter", return_value={"x": {"disable-model-invocation": "true"}}):
            with self.assertRaises(ValueError):
                pkg.claude_code_files(files)
        files = {"skills/x/SKILL.md": b"---\nname: x\ndescription: d\n---\nbody\n"}
        with mock.patch.object(pkg, "claude_code_frontmatter", return_value={"x": {"disable-model-invocation": True}}):
            with self.assertRaises(ValueError):
                pkg.claude_code_files(files)
        with mock.patch.object(pkg, "claude_code_frontmatter", return_value={"x": {"disable-model-invocation": "true"}}):
            out = pkg.claude_code_files(files)["skills/x/SKILL.md"].decode()
        self.assertEqual(out, "---\nname: x\ndescription: d\ndisable-model-invocation: true\n---\nbody\n")

    def test_release_zips_keep_spec_only_frontmatter(self):
        import zipfile
        for name in (pkg.ZIP_NAME, pkg.OPENAI_ZIP_NAME):
            with zipfile.ZipFile(ROOT / "releases" / name) as zf:
                for member in zf.namelist():
                    if member.endswith("/SKILL.md"):
                        fields = pkg.frontmatter(zf.read(member).decode("utf-8"))[0]
                        self.assertEqual(set(fields) - pkg.ALLOWED_KEYS, set(), (name, member))

    def test_generated_skills_copy_their_source_folders(self):
        # Read from plugins/unknowns/ on disk. No shared references are vendored, and
        # claude-code/skill-frontmatter.json adds a key to no skill, so each generated
        # skill folder is its source folder; a skill that gains a key changes this test.
        self.assertEqual(pkg.claude_code_frontmatter(), {})
        for skill in self.skills:
            generated = ROOT / "plugins" / "unknowns" / "skills" / skill.name
            self.assertEqual(pkg.source_files(skill), pkg.source_files(generated), skill.name)

    def test_source_and_generated_skill_bodies_are_identical(self):
        for skill in self.skills:
            generated = ROOT / "plugins" / "unknowns" / "skills" / skill.name / "SKILL.md"
            self.assertEqual((skill / "SKILL.md").read_bytes(), generated.read_bytes(), skill.name)

    def test_no_repository_files_shipped(self):
        allowed = {".claude-plugin", "README.md", "LICENSE", "NOTICE", "skills", "agents"}
        self.assertEqual({name.split("/")[0] for name in self.files}, allowed)
        for folder in ("agents",):
            self.assertEqual(pkg.source_files(ROOT / "claude-code" / folder),
                             {key[len(folder) + 1:]: data for key, data in self.files.items()
                              if key.startswith(folder + "/")})

    def test_no_code_or_hooks_shipped(self):
        for path in (ROOT / "plugins" / "unknowns").rglob("*"):
            if path.is_file():
                rel = path.relative_to(ROOT / "plugins" / "unknowns").as_posix()
                self.assertEqual(pkg.shipped_violations({rel: path.read_bytes()}), [])
        for filename in (pkg.ZIP_NAME, pkg.OPENAI_ZIP_NAME):
            with zipfile.ZipFile(ROOT / "releases" / filename) as archive:
                files = {name.split("/", 1)[1]: archive.read(name) for name in archive.namelist()}
                self.assertEqual(pkg.shipped_violations(files), [], filename)
        for rel in ("hooks/hooks.json", "skills/tweakable-plan/scripts/run.md", "skills/tweakable-plan/assets/icon.svg",
                    "skills/tweakable-plan/run.py", "run.sh", "page.js", "main.ts", "image.png",
                    "skills/tweakable-plan/icon.png", ".claude-plugin/logo.png"):
            self.assertTrue(pkg.shipped_violations({rel: b"example"}), rel)
        self.assertEqual(pkg.shipped_violations({pkg.CLAUDE_ICON_PATH: b"example"}), [])

    def test_claude_listing_icon(self):
        data = self.files[pkg.CLAUDE_ICON_PATH]
        self.assertEqual(data, pkg.CLAUDE_ICON.read_bytes())
        self.assertEqual(pkg.validate_png_icon(data), [])
        header = b"\x89PNG\r\n\x1a\n" + b"\x00\x00\x00\x0dIHDR"
        size = lambda w, h: header + w.to_bytes(4, "big") + h.to_bytes(4, "big")
        self.assertTrue(pkg.validate_png_icon(size(512, 256)))
        self.assertTrue(pkg.validate_png_icon(size(256, 256)))
        self.assertTrue(pkg.validate_png_icon(size(4096, 4096)))
        self.assertTrue(pkg.validate_png_icon(b"<svg/>"))
        self.assertEqual(pkg.validate_png_icon(size(1024, 1024)), [])
        with zipfile.ZipFile(ROOT / "releases" / pkg.OPENAI_ZIP_NAME) as archive:
            self.assertNotIn("unknowns/" + pkg.CLAUDE_ICON_PATH, archive.namelist())

    def test_openai_interfaces(self):
        for skill in self.skills:
            text = (skill / "agents/openai.yaml").read_text(encoding="utf-8")
            self.assertIn("allow_implicit_invocation: true", text)
            prompt = re.search(r"  default_prompt: (.+)", text).group(1)
            self.assertTrue(json.loads(prompt).startswith("Use $unknowns:" + skill.name + " to "))
        interface, assets = pkg.openai_parts()
        self.assertEqual(interface["displayName"], "Know Your Unknowns")
        self.assertEqual(len(interface["defaultPrompt"]), 3)
        self.assertEqual(pkg.validate_openai_interface(interface, assets), [])

    def test_openai_listing_prompts_name_a_skill(self):
        # The listing prompts use the same $unknowns:<skill> mention as agents/openai.yaml.
        interface, assets = pkg.openai_parts()
        names = {skill.name for skill in self.skills}
        self.assertEqual(pkg.validate_openai_interface(interface, assets, skill_names=names), [])
        for prompt in ("Use unknowns:quiz to quiz me.", "Use $unknowns:missing to run it.", "Quiz me."):
            with self.subTest(prompt=prompt):
                changed = dict(interface, defaultPrompt=[prompt])
                errors = pkg.validate_openai_interface(changed, assets, skill_names=names)
                self.assertTrue(any("$unknowns:<skill>" in e for e in errors), errors)

    def test_shipped_text_uses_lf_on_disk(self):
        # Read from disk: the packager strips CR from what it packs, so the bytes it
        # returns cannot show a source or a generated file that holds one.
        roots = [ROOT / "skills", ROOT / "claude-code", ROOT / "packaging", ROOT / "plugins" / "unknowns"]
        paths = [p for root in roots for p in root.rglob("*") if p.is_file() and p.suffix != ".png"]
        paths.append(ROOT / "plugin-manifest.json")
        self.assertGreater(len(paths), 50)
        for path in paths:
            self.assertNotIn(b"\r", path.read_bytes(), path.relative_to(ROOT).as_posix())

    def test_zips_reproducible_and_versioned(self):
        version = json.loads(pkg.MANIFEST.read_text(encoding="utf-8"))["version"]
        for filename, files, manifest in (
            (pkg.ZIP_NAME, self.files, ".claude-plugin/plugin.json"),
            (pkg.OPENAI_ZIP_NAME, pkg.openai_files(self.files), ".codex-plugin/plugin.json"),
        ):
            fresh = pkg.zip_bytes(files)
            self.assertEqual(fresh, pkg.zip_bytes(files))
            self.assertEqual(fresh, (ROOT / "releases" / filename).read_bytes())
            with zipfile.ZipFile(io.BytesIO(fresh)) as archive:
                self.assertEqual({p.split("/")[0] for p in archive.namelist()}, {"unknowns"})
                self.assertEqual(json.loads(archive.read("unknowns/" + manifest))["version"], version)
                for info in archive.infolist():
                    self.assertEqual(info.compress_type, zipfile.ZIP_STORED)
                    self.assertEqual(info.date_time, (1980, 1, 1, 0, 0, 0))
                    self.assertEqual(info.create_system, 3)
                    self.assertEqual(info.external_attr >> 16, 0o644)

    def test_openai_zip_has_skills_and_assets_but_no_claude_agents_or_hooks(self):
        with zipfile.ZipFile(ROOT / "releases" / pkg.OPENAI_ZIP_NAME) as archive:
            names = set(archive.namelist())
            self.assertFalse(any(p.startswith(("unknowns/hooks/", "unknowns/agents/",
                                               "unknowns/.claude-plugin/")) for p in names))
            self.assertIn("unknowns/.codex-plugin/plugin.json", names)
            self.assertTrue({"unknowns/assets/icon.svg", "unknowns/assets/logo.svg"} <= names)
            # agents/openai.yaml is per-skill interface metadata, not a Claude agent.
            self.assertEqual({p for p in names if p.startswith("unknowns/skills/")},
                             {"unknowns/" + p for p in self.files if p.startswith("skills/")})

    def test_digest_requires_version_bump_without_unreleased_notes(self):
        with tempfile.TemporaryDirectory() as temp:
            release = Path(temp) / "plugin-release.json"
            changelog = Path(temp) / "CHANGELOG.md"
            changelog.write_bytes(b"# Changelog\n\n## [0.9.2]\n\nReleased notes.\n")
            with mock.patch.object(pkg, "RELEASE", release), mock.patch.object(pkg, "CHANGELOG", changelog):
                self.assertEqual(pkg.record_release(self.files), [])
                recorded = release.read_bytes()
                changed = dict(self.files)
                changed["skills/tweakable-plan/SKILL.md"] += b"\nChanged content\n"
                self.assertTrue(pkg.record_release(changed))
                self.assertEqual(release.read_bytes(), recorded)
                self.assertTrue(pkg.check_release(changed))
                self.assertEqual(pkg.check_release(self.files), [])

    def test_digest_can_be_regenerated_at_same_version_with_unreleased_notes(self):
        with tempfile.TemporaryDirectory() as temp:
            release = Path(temp) / "plugin-release.json"
            changelog = Path(temp) / "CHANGELOG.md"
            changelog.write_bytes(b"# Changelog\n\n## [Unreleased]\n\n- Portable package in progress.\n")
            with mock.patch.object(pkg, "RELEASE", release), mock.patch.object(pkg, "CHANGELOG", changelog):
                self.assertEqual(pkg.record_release(self.files), [])
                recorded = json.loads(release.read_bytes())
                changed = dict(self.files)
                changed["skills/tweakable-plan/SKILL.md"] += b"\nUnreleased change\n"
                self.assertTrue(pkg.check_release(changed), "--check must reject a stale record even during development")
                self.assertEqual(pkg.record_release(changed), [])
                updated = json.loads(release.read_bytes())
                self.assertEqual(updated["version"], recorded["version"])
                self.assertNotEqual(updated["digest"], recorded["digest"])
                self.assertEqual(pkg.check_release(changed), [])

    def test_manifest_only_mutation_requires_unreleased_notes_or_version_bump(self):
        with tempfile.TemporaryDirectory() as temp:
            release = Path(temp) / "plugin-release.json"
            changelog = Path(temp) / "CHANGELOG.md"
            changelog.write_bytes(b"## [0.9.2]\n\nReleased.\n")
            with mock.patch.object(pkg, "RELEASE", release), mock.patch.object(pkg, "CHANGELOG", changelog):
                self.assertEqual(pkg.record_release(self.files), [])
                recorded = release.read_bytes()
                changed = dict(self.files)
                manifest = json.loads(changed[".claude-plugin/plugin.json"])
                manifest["description"] += " Manifest-only mutation."
                changed[".claude-plugin/plugin.json"] = json.dumps(manifest).encode()
                self.assertTrue(pkg.record_release(changed))
                self.assertTrue(pkg.check_release(changed))
                self.assertEqual(release.read_bytes(), recorded)

    def test_manifest_version_and_json_format_do_not_change_content_digest(self):
        changed = dict(self.files)
        manifest = json.loads(changed[".claude-plugin/plugin.json"])
        manifest["version"] = "99.0.0"
        changed[".claude-plugin/plugin.json"] = json.dumps(manifest, sort_keys=True).encode()
        self.assertEqual(pkg.content_digest(changed), pkg.content_digest(self.files))

    def test_unreleased_entry_must_contain_notes(self):
        with tempfile.TemporaryDirectory() as temp:
            changelog = Path(temp) / "CHANGELOG.md"
            with mock.patch.object(pkg, "CHANGELOG", changelog):
                self.assertFalse(pkg.has_unreleased_notes())
                for text in ("# Changelog\n", "## [Unreleased]\n\n", "## [Unreleased]\n\n### Added\n<!-- pending -->\n",
                             "## [Unreleased]\n\n## [0.9.2]\n\nReleased notes.\n"):
                    with self.subTest(text=text):
                        changelog.write_bytes(text.encode())
                        self.assertFalse(pkg.has_unreleased_notes())
                        release = Path(temp) / "plugin-release.json"
                        with mock.patch.object(pkg, "RELEASE", release):
                            self.assertEqual(pkg.record_release(self.files), [])
                            changed = dict(self.files, **{"README.md": b"changed"})
                            self.assertTrue(pkg.record_release(changed))
                changelog.write_bytes(b"## [Unreleased]\r\n\r\n- Pending release.\r\n")
                self.assertTrue(pkg.has_unreleased_notes())

    def test_missing_relative_paths_are_rejected(self):
        with tempfile.TemporaryDirectory() as temp:
            skill = Path(temp) / "tweakable-plan"
            import shutil
            shutil.copytree(ROOT / "skills" / "tweakable-plan", skill)
            body = skill / "SKILL.md"
            body.write_bytes(body.read_bytes() + b"\nRead references/missing.md and [guide](guide.md).\n")
            errors = pkg.validate_skill(skill, self.files)
            self.assertTrue(any("references/missing.md" in e for e in errors), errors)
            self.assertTrue(any("guide.md" in e for e in errors), errors)

    def test_markdown_resources_validate_file_references(self):
        skill = ROOT / "skills" / "tweakable-plan"
        resource = "skills/tweakable-plan/references/check.md"
        for pointer in ("`docs/missing.md`", "`missing.md`", "`references/missing.md`",
                        "[missing](missing.md)", "`../outside.md`",
                        "`docs/missing file$.md`"):
            with self.subTest(pointer=pointer):
                changed = dict(self.files)
                changed[resource] = ("Read " + pointer + ".\n").encode()
                self.assertTrue(any("missing generated relative path" in e
                                    for e in pkg.validate_skill(skill, changed)))
        changed = dict(self.files)
        changed[resource] = b"Read `guide.md`, `docs/guide.md` and `../SKILL.md`.\n"
        changed[resource] += b"Also read `docs/guide file$.md`.\n"
        changed[resource] += b"Use `IMPLEMENTATION_NOTES.md`, `DEVIATIONS.md`, `CHANGELOG.md`, `CLAUDE.md` and `.gitignore` for project records.\n"
        changed["skills/tweakable-plan/references/guide.md"] = b"Guide.\n"
        changed["skills/tweakable-plan/docs/guide.md"] = b"Guide.\n"
        changed["skills/tweakable-plan/docs/guide file$.md"] = b"Guide.\n"
        self.assertEqual(pkg.validate_skill(skill, changed), [])
        changed["skills/tweakable-plan/SKILL.md"] += b"\nRead `docs/missing-in-body.md`.\n"
        self.assertTrue(any("docs/missing-in-body.md" in e
                            for e in pkg.validate_skill(skill, changed)))

    def test_official_skill_limits_are_enforced(self):
        import shutil
        source = ROOT / "skills" / "tweakable-plan"
        text = (source / "SKILL.md").read_text(encoding="utf-8")
        cases = {
            "claude-plan": ("reserved words", text.replace("name: tweakable-plan", "name: claude-plan", 1)),
            "tweakable-plan": ("XML tags", text.replace("description: >\n", "description: >\n  <plan>\n", 1)),
        }
        for folder, (message, changed) in cases.items():
            with self.subTest(message=message), tempfile.TemporaryDirectory() as temp:
                skill = Path(temp) / folder
                shutil.copytree(source, skill)
                (skill / "SKILL.md").write_bytes(changed.encode("utf-8"))
                errors = pkg.validate_skill(skill, self.files)
                self.assertTrue(any(message in e for e in errors), errors)
        with tempfile.TemporaryDirectory() as temp:
            skill = Path(temp) / "tweakable-plan"
            shutil.copytree(source, skill)
            (skill / "SKILL.md").write_bytes((text + "line\n" * 500).encode("utf-8"))
            errors = pkg.validate_skill(skill, self.files)
            self.assertTrue(any("exceeds 500 lines" in e for e in errors), errors)

    def test_a_skill_with_a_tool_list_is_rejected(self):
        import shutil
        source = ROOT / "skills" / "quiz"
        text = (source / "SKILL.md").read_text(encoding="utf-8")
        with tempfile.TemporaryDirectory() as temp:
            skill = Path(temp) / "quiz"
            shutil.copytree(source, skill)
            (skill / "SKILL.md").write_bytes(text.replace("name: quiz\n", "name: quiz\nallowed-tools: Read Grep\n", 1).encode("utf-8"))
            errors = pkg.validate_skill(skill, self.files)
            self.assertTrue(any("allowed-tools" in e for e in errors), errors)

    def test_changed_content_needs_a_later_version_than_the_base(self):
        version = json.loads((ROOT / "plugin-manifest.json").read_text(encoding="utf-8"))["version"]
        digest = pkg.content_digest(self.files)
        major, minor, patch = pkg._version_key(version)[:3]
        later = "%d.%d.%d" % (major, minor, patch + 1)
        cases = (
            ("same content, same version", {"version": version, "digest": digest}, False),
            ("changed content, same version", {"version": version, "digest": "0" * 64}, True),
            ("changed content, base is earlier", {"version": "0.0.1", "digest": "0" * 64}, False),
            ("changed content, base is later", {"version": later, "digest": "0" * 64}, True),
            ("changed content, base version unreadable", {"version": "banana", "digest": "0" * 64}, True),
        )
        for label, base, fails in cases:
            with self.subTest(label), mock.patch.object(pkg, "release_at", return_value=base):
                errors = pkg.check_against("origin/main", self.files)
                self.assertEqual(bool(errors), fails, errors)
                if fails:
                    self.assertIn("cannot compare" if base["version"] == "banana" else "bump version", errors[0])

    def test_versions_order_as_semver_orders_them(self):
        ordered = ["1.1.2", "1.2.0-rc.1", "1.2.0-rc.2", "1.2.0-rc.10", "1.2.0-rc.beta", "1.2.0", "1.2.1", "1.10.0"]
        keys = [pkg._version_key(v) for v in ordered]
        self.assertEqual(keys, sorted(keys))
        self.assertEqual(len(set(keys)), len(keys))
        self.assertIsNone(pkg._version_key("1.2"))
        self.assertIsNone(pkg._version_key("banana"))

    def test_against_needs_check_and_a_readable_ref(self):
        script = str(ROOT / "tools/package.py")
        alone = subprocess.run([sys.executable, script, "--against", "HEAD"], capture_output=True)
        self.assertEqual(alone.returncode, 2)
        import shutil
        if shutil.which("git") is None or subprocess.run(
                ["git", "rev-parse", "--git-dir"], cwd=str(ROOT), capture_output=True).returncode != 0:
            self.skipTest("not a git checkout")
        empty = subprocess.run([sys.executable, script, "--check", "--against", ""], capture_output=True)
        self.assertEqual(empty.returncode, 2)
        missing = subprocess.run([sys.executable, script, "--check", "--against", "no-such-ref"], capture_output=True)
        self.assertEqual(missing.returncode, 1)
        self.assertIn(b"cannot read plugin-release.json", missing.stdout)

    def test_changelog_newest_version_is_the_manifest_version(self):
        # The release order moves [Unreleased] under the new version; a bump without its
        # section, or a section without its bump, stops here.
        version = json.loads((ROOT / "plugin-manifest.json").read_text(encoding="utf-8"))["version"]
        headings = re.findall(r"^## \[?(\d+\.\d+\.\d+[0-9A-Za-z.-]*)\]?", (ROOT / "CHANGELOG.md").read_text(encoding="utf-8"), re.M)
        self.assertTrue(headings)
        self.assertEqual(headings[0], version)

    def test_bad_frontmatter_is_rejected(self):
        for text in (
            "name: plan\n",
            "---\nname plan\n---\nbody",
            "---\nname: plan\nname: quiz\n---\nbody",
            "---\ndescription: plain: broken\n---\nbody",
            "---\ndescription: >\n x\n---\nbody",
        ):
            with self.subTest(text=text), self.assertRaises(ValueError):
                pkg.frontmatter(text)

    def test_folded_frontmatter(self):
        fields, _, body = pkg.frontmatter("---\nname: plan\ndescription: >\n  First line\n  second line\n---\nbody")
        self.assertEqual(fields["description"], "First line second line\n")
        self.assertEqual(body, "body")

    def test_python37_syntax(self):
        # Available on the supported current CI interpreter; the packager uses no
        # runtime evaluated generic annotations and no dependencies.
        ast.parse((ROOT / "tools/package.py").read_text(encoding="utf-8"), feature_version=(3, 7))

    def test_legacy_console_encoding(self):
        env = dict(os.environ, PYTHONIOENCODING="ascii")
        result = subprocess.run([sys.executable, str(ROOT / "tools/package.py"), "--check"],
                                capture_output=True, env=env)
        self.assertEqual(result.returncode, 0, result.stderr)
        result.stdout.decode("ascii")


if __name__ == "__main__":
    unittest.main()
