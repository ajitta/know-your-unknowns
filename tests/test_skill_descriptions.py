"""Guard the short descriptions the Claude Desktop / web skill zips ship with.

`scripts/skill-descriptions.json` holds one description per skill, within the
200-character maximum the Customize → Skills upload form documents. Since 0.13.0
the SKILL.md descriptions are the same texts (owner ruling 2026-11-12), and
`scripts/build-skill-zips.py` still reads this file for the upload zips. Two
copies of one text can drift, so this file pins them together, and pins the part
that matters: a description may lose words, never a trigger phrase the README
advertises.

Asserted:
  * one entry per skill folder, and no entry without a skill
  * every short description is within the documented 200-character limit
  * every SKILL.md description equals its entry in the file, character for character
  * every English trigger phrase the README advertises for a skill survives in
    that skill's short description (the Korean ones are covered by evals, exactly
    as in test_trigger_containment)
  * `scripts/build-skill-zips.py` builds every skill cleanly and the result is a
    single-folder zip holding SKILL.md, with no plugin-root paths left in it

Run with: python3 -m unittest tests.test_skill_descriptions -v
"""
import json
import os
import re
import subprocess
import sys
import tempfile
import unittest
import zipfile
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from test_trigger_containment import HANGUL, ROOT, description_value, readme_phrases  # noqa: E402

DESC_MAX = 200
SHORT_PATH = Path(ROOT) / "scripts" / "skill-descriptions.json"
SKILLS_DIR = Path(ROOT) / "plugins" / "unknowns" / "skills"


def short_descriptions():
    data = json.loads(SHORT_PATH.read_text(encoding="utf-8"))
    return {k: v for k, v in data.items() if not k.startswith("_")}


def skill_names():
    return {p.name for p in SKILLS_DIR.iterdir() if (p / "SKILL.md").exists()}


class ShortDescriptionTest(unittest.TestCase):
    def test_every_skill_has_one_and_only_skills_do(self):
        self.assertEqual(set(short_descriptions()), skill_names())

    def test_within_the_documented_limit(self):
        too_long = {
            name: len(text)
            for name, text in short_descriptions().items()
            if len(text) > DESC_MAX
        }
        self.assertEqual(
            too_long, {},
            "short descriptions over the %d-character upload limit: %s"
            % (DESC_MAX, too_long),
        )

    def test_skill_md_descriptions_are_the_same_texts(self):
        short = short_descriptions()
        for folder in (Path(ROOT) / "skills", SKILLS_DIR):
            for name, text in sorted(short.items()):
                content = (folder / name / "SKILL.md").read_text(encoding="utf-8")
                frontmatter = re.match(r"^---\n(.*?)\n---\n", content, re.DOTALL).group(1)
                self.assertEqual(
                    description_value(frontmatter), text,
                    "%s/%s/SKILL.md and scripts/skill-descriptions.json differ"
                    % (folder.name, name),
                )

    def test_keeps_every_english_trigger_phrase(self):
        wanted = defaultdict(set)
        for _, skill, phrase in readme_phrases(os.path.join(ROOT, "README.md")):
            if skill and not HANGUL.search(phrase):
                wanted[skill].add(phrase)
        short = short_descriptions()
        misses = [
            "%s: %r" % (skill, phrase)
            for skill, phrases in sorted(wanted.items())
            for phrase in sorted(phrases)
            if phrase.lower() not in short.get(skill, "").lower()
        ]
        self.assertEqual(
            misses, [],
            "README-advertised trigger phrases dropped from the short "
            "description used by the skill zips:\n" + "\n".join(misses),
        )


class SkillZipBuildTest(unittest.TestCase):
    def test_builds_clean_single_folder_zips(self):
        with tempfile.TemporaryDirectory() as out:
            result = subprocess.run(
                [sys.executable, os.path.join(ROOT, "scripts", "build-skill-zips.py"),
                 "--out", out],
                capture_output=True, text=True,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            built = sorted(Path(out).glob("*.zip"))
            self.assertEqual({p.stem for p in built}, skill_names())
            for archive in built:
                with zipfile.ZipFile(archive) as zf:
                    names = zf.namelist()
                    roots = {n.split("/")[0] for n in names}
                    self.assertEqual(
                        roots, {archive.stem},
                        "%s must hold exactly one top-level folder" % archive.name,
                    )
                    self.assertIn("%s/SKILL.md" % archive.stem, names)
                    for name in names:
                        self.assertIn(Path(name).suffix, {".md", ".yaml", ".yml", ".json"})
                    self.assertFalse(any("/assets/" in n or "/scripts/" in n for n in names))
                    body = zf.read("%s/SKILL.md" % archive.stem).decode("utf-8")
                self.assertNotIn(
                    "/references/", body,
                    "%s points at a references/ folder, and no skill has a reference file yet; "
                    "add the file and change this test with it (docs/skill-authoring-guide.md)"
                    % archive.name,
                )
                self.assertNotIn("$ARGUMENTS", body)
                self.assertNotIn(
                    "${CLAUDE_PLUGIN_ROOT}", body,
                    "%s keeps a plugin-only substitution" % archive.name,
                )

    def test_skill_bodies_name_no_plugin_root_or_reference_paths(self):
        for skill_md in sorted(SKILLS_DIR.glob("*/SKILL.md")):
            with self.subTest(skill=skill_md.parent.name):
                text = skill_md.read_text(encoding="utf-8")
                self.assertNotIn("CLAUDE_PLUGIN_ROOT", text)
                self.assertNotIn("/references/", text)

    def build(self, *extra):
        out = tempfile.mkdtemp()
        self.addCleanup(__import__("shutil").rmtree, out, True)
        result = subprocess.run(
            [sys.executable, os.path.join(ROOT, "scripts", "build-skill-zips.py"),
             "--out", out, *extra],
            capture_output=True, text=True,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        return Path(out)

    def test_local_target_keeps_full_frontmatter_and_standalone_instructions(self):
        out = self.build("--target", "local") / "local"
        self.assertEqual({p.name for p in out.iterdir()}, skill_names())
        body = (out / "blindspot" / "SKILL.md").read_text(encoding="utf-8")
        original = (SKILLS_DIR / "blindspot" / "SKILL.md").read_text(encoding="utf-8")
        self.assertNotIn("$ARGUMENTS", body)
        self.assertNotIn("argument-hint:", body)
        # full description, frontmatter byte-for-byte
        self.assertEqual(body.split("\n---\n", 1)[0], original.split("\n---\n", 1)[0])
        self.assertNotIn("${CLAUDE_PLUGIN_ROOT}", body)
        self.assertEqual({p.name for p in (out / "blindspot").iterdir()}, {"SKILL.md", "agents"})
        buy_in = (out / "buy-in" / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("independent-reviewer", buy_in)
        self.assertNotIn("unknowns:independent-reviewer", buy_in)
        self.assertNotIn("unknowns:unknowns-scout",
                         (out / "blindspot" / "SKILL.md").read_text(encoding="utf-8"))

if __name__ == "__main__":
    unittest.main()
