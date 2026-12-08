# Repository guidance

Know Your Unknowns packages eleven skills (the `unknowns` skill and the ten functions it runs) and two Claude Code agents. The texts are written for claude-fable-5-2 at effort high. The owner writes in Korean; write new repository files and new IMPLEMENTATION_NOTES.md entries in English, and preserve existing records and translations. docs/handoff.md is the one document the owner keeps in Korean; an edit inside an existing Korean document, a freeze banner included, follows that document's language, so each file stays in one language. README.md and README.ko.md are the only README languages and must keep matching structure.

## Commands

Run from the repository root:

```bash
python3 tools/package.py
python3 tools/package.py --check
python3 -m unittest discover -s tests -v
claude plugin validate --strict plugins/unknowns
claude plugin validate --strict .
python3 scripts/build-skill-zips.py
```

## Layout and editing rules

- Source skills live in skills/. Each skill folder is self-contained: nothing is shared between skills. At 1.0.1 no skill has a reference file; adding one is a decision (docs/skill-authoring-guide.md) made together with the tests that hold the current file set. Deliverables are Markdown in the conversation, except the files a skill names (the deviation log, the quiz key, a runnable prototype or full-length draft).
- Claude Code agent sources live in claude-code/agents/. The plugin ships no hooks or executable code. Only Markdown, YAML, JSON, SVG, LICENSE, and NOTICE files are allowed, plus one PNG: `.claude-plugin/icon.png`, the Claude listing icon. SVG assets are for the OpenAI listing.
- plugin-manifest.json is the source manifest. packaging/ contains the shipped README, the Claude listing icon (icon.png), and OpenAI interface fields and SVG assets.
- plugins/unknowns/, releases/know-your-unknowns.zip, releases/know-your-unknowns-openai.zip, and plugin-release.json are generated and committed. Edit sources and run tools/package.py; never edit generated output by hand.
- .claude-plugin/marketplace.json points only to ./plugins/unknowns. Tests, docs, and evals stay at the repository root and are never installed.
- At an unchanged plugin version, tools/package.py updates plugin-release.json for changed shipped content only while CHANGELOG.md has a non-empty ## [Unreleased] entry. Use that on a work branch: a pull request that changes shipped content merges with its version bump, because in Claude Code new installs from either marketplace take main while existing installs update only when the version changes. Otherwise bump the version before rebuilding, and always regenerate before running --check.
- Follow .claude/rules/skill-writing.md for skill and agent prose. Anthropic's skill authoring best practices are the standard, and where that file disagrees with them the practices are followed and the file is changed (owner's ruling 2026-12-08). A text says what it is for, what it works from, the steps where order matters, the grounds for judgment and what it returns (rules 1 and 2), with one name per thing across all thirteen texts (rule 9); a change that can alter what a text returns is judged by a run, made on the owner's approval (rule 14). Preserve each description's gate, which a test pins word for word (rule 18). Nothing is promised for other models; a run on claude-opus-5-5 at effort high is enough to judge a description or a body (rule 14, owner's word 2026-12-08). Each skill description is 200 characters or fewer and equals its entry in scripts/skill-descriptions.json (rule 18).
- Text files use LF. Write UTF-8 bytes or explicitly request LF on Windows. Release zips use ZIP_STORED, fixed timestamps and modes, and Unix create_system for byte reproducibility.
- CI runs ordinary package tests and strict plugin/marketplace validation. Keep build tools portable to Windows and quote paths containing spaces or dollar signs. Both agents inherit every tool; agent and skill text carries no tool lists, read-only contracts or other guard prose (.claude/rules/skill-writing.md rule 17). Rule 0 of that file is the plugin's purpose: three cells of what the user and the AI know (adapted from the Johari window's Blind, Hidden and Unknown panes; shipped text says them in plain words: what the user does not know and the AI does, what the AI does not know, what neither knows), in any domain, judged by the outcome rather than the output; every skill decision follows it.
- Keep console messages ASCII; configure stdout and stderr with errors="replace" so legacy Windows consoles cannot crash the packager.

## Release

After merging the versioned change with passing CI, an annotated tag unknowns--vX.Y.Z triggers .github/workflows/release.yml. It checks the tag, generated output, tests, and zip manifest versions before attaching both committed zips with release notes from the tag. Never push, tag, or change main unless the user authorizes it.
