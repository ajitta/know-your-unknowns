# Repository guidance

What this repository produces is one plugin, Know Your Unknowns. It ships eleven skills, `unknowns` and the ten functions it can run, together with two Claude Code agents. All thirteen texts target claude-fable-5-2 at effort high.

Languages: the owner writes in Korean, but anything new you add to the repository, including a new IMPLEMENTATION_NOTES.md entry, is in English. Earlier records are kept as written, and existing translations are kept. The single document the owner maintains in Korean is docs/handoff.md. If you edit inside a document that is already Korean, keep to Korean there, since a document keeps to one language; the one mixed document is IMPLEMENTATION_NOTES.md, whose entries before 2026-10-26 are Korean. Korean eval cases (the `*-ko-*` prompts, and graders that quote Korean) are test material and stay Korean. Shipped sources (skills/, claude-code/, packaging/, plugin-manifest.json) hold no Korean, which a test checks. READMEs exist in two languages, README.md and README.ko.md, and the two must keep the same structure.

Rules that bind are also in docs/handoff.md, in Korean: the conditions written on its open items, what to watch for when a run is read (지켜볼 것), how a run is judged beyond rule 14 and the order of a release (판정과 릴리스), the owner's standing decisions (다른 곳에 없는 소유자 결정), and which branches may be deleted (브랜치 규칙). Its 상태 section says where the work stands; check it against the repository and trust the repository where they differ.

## Commands

Run these at the repository root:

```bash
python3 tools/package.py
python3 tools/package.py --check
python3 -m unittest discover -s tests -v
claude plugin validate --strict plugins/unknowns
claude plugin validate --strict .
python3 scripts/build-skill-zips.py
```

The two `claude` commands need the Claude Code CLI (`npm install -g @anthropic-ai/claude-code`, Node.js 22 or later). On a branch that changes shipped content, also run `python3 tools/package.py --check --against origin/main` (see Versions).

## Layout and editing rules

- **Skills.** Each skill's source is its own folder under skills/, and no file is shared between folders. Each folder holds SKILL.md and agents/openai.yaml, and no skill has a reference file. Giving one a reference file is a decision recorded in docs/skill-authoring-guide.md, taken together with a change to the tests that pin the present set of files. What a skill hands back is Markdown in the conversation; the exceptions are files a skill itself names (the deviation record, the quiz answer key, a runnable prototype, a full-length draft).
- **Agents.** Agent sources sit in claude-code/agents/. Nothing executable ships, and no hooks. The allowed shipped file types are Markdown, YAML, JSON, SVG, LICENSE and NOTICE, plus exactly one PNG, `.claude-plugin/icon.png`, which is the Claude listing icon. SVG files serve the OpenAI listing.
- **Manifest and packaging.** The source manifest is plugin-manifest.json. Under packaging/ are the shipped README, the Claude listing icon (icon.png), and the OpenAI interface fields with their SVG assets.
- **Generated output.** tools/package.py writes plugins/unknowns/, releases/know-your-unknowns.zip, releases/know-your-unknowns-openai.zip and plugin-release.json, and all four are committed. Change the sources and rerun the packager; generated files are never hand-edited.
- **Install scope.** .claude-plugin/marketplace.json refers to ./plugins/unknowns and nothing else, so tests, docs and evals, which live at the repository root, are never installed.
- **Versions.** With the version unchanged, the packager updates plugin-release.json for altered shipped content only while CHANGELOG.md holds a non-empty ## [Unreleased] section; use that on work branches. Outside that case, bump the version first and then rebuild. Always regenerate before you run --check. Claude Code installs from either marketplace give new users what is on main but update existing users only on a version change, so a pull request that alters shipped content is merged together with its version bump. CI checks a pull request for this with `python3 tools/package.py --check --against origin/<base>`: its `version-bump` job fails while shipped content differs from the base branch's at a version no later than the base's. The job reports and does not block: main has no branch protection, so whoever merges reads it. The command compares with the tip of the ref, so a local branch is merged up to its base before it is run. A change that ships nothing is recorded in CHANGELOG.md under `### Changed (developer-only)` or `### Checked (developer-only)`, in `## [Unreleased]` until a version takes it; while that section holds notes the packager also rebuilds changed shipped content at the same version, and `--check --against` is then the check that tells.
- **Writing the texts.** Prose in skills and agents follows .claude/rules/skill-writing.md, under Anthropic's skill authoring best practices: if the rules file and the practices conflict, the practices win and the rules file is corrected (owner's ruling 2026-12-08), except for the model a judging run uses, which the owner ruled, and the practices docs/skill-authoring-guide.md lists as not adopted. Rule 14 sets how a change is judged (reading the diff, a review of its conditions, or a run); a run needs the owner's approval, and claude-opus-5-5 at effort high suffices for it. No promise is made for any other model. Each description ends in a gate that a test checks character for character, so leave gates as they are; skill descriptions are 200 characters at most and equal their entries in scripts/skill-descriptions.json (rule 18).
- **Purpose.** Rule 0 of the rules file defines why the plugin exists: three cells of what the user and the AI know, taken from the Blind, Hidden and Unknown panes of the Johari window. Shipped text never uses the pane names; it says what the user does not know and the AI does, what the AI does not know, and what neither knows. The cells apply to any field, and success is measured by the outcome, not by the output. Every decision about a skill answers to this rule.
- **Files and zips.** Line endings are LF; on Windows, write UTF-8 bytes or request LF explicitly. The release zips are byte-reproducible: ZIP_STORED, fixed timestamps and modes, Unix create_system.
- **CI and portability.** CI runs the package tests plus strict validation of both the plugin and the marketplace. Keep build tools working on Windows, and quote any path that contains a space or a dollar sign. Both agents inherit all tools, and no agent or skill text contains tool lists, read-only promises or other guard prose (.claude/rules/skill-writing.md rule 17); a test refuses `tools:` in an agent's frontmatter and the packager refuses `allowed-tools` in a skill's, and the prose is checked by reading.
- **Console output.** The packager's console messages are ASCII. Every script run from a console (the packager, `scripts/build-skill-zips.py`, both eval runners) sets errors="replace" on stdout and stderr, so an old Windows console cannot make it crash. `tests/test_console.py` checks that each sets it and that the packager is ASCII, and `tests/test_eval_scaffold.py` runs a failed batch of the single-turn runner on an ASCII console (on POSIX; the test is skipped on Windows, so the Windows leg of CI does not exercise it).

## Release

After the versioned change is merged and CI is green, pushing an annotated tag unknowns--vX.Y.Z triggers .github/workflows/release.yml. The workflow verifies the tag (annotated, named for the manifest version, pointing at a commit on main), the generated files, the tests, the version recorded in each zip's manifest and that CHANGELOG.md holds no [Unreleased] notes, and then attaches the two committed zips, using the tag message as release notes. Do not commit to main directly: work on a branch, and push, tag or merge only with the user's authorization.
