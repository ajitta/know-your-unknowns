"""Guard the portable package: self-contained skills, agents that inherit tools, the descriptions' gate.

A skill text says what it is for, what it works from, its steps, the grounds for judgment and what
it returns (.claude/rules/skill-writing.md), and no test here pins a sentence or a step of a skill body. What a body does is
judged by running it (docs/handoff.md).
"""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLUGIN = ROOT / "plugins" / "unknowns"
MISSING_TOOL = "Without a tool, do the step in the conversation and say what could not be checked."
# Owner ruling 2026-11-12: the descriptions are the short set, the limit the Customize ›
# Skills upload form documents, so one text serves the plugin and the upload zips.
DESCRIPTION_MAX = 200


def skill(name):
    return (PLUGIN / "skills" / name / "SKILL.md").read_text(encoding="utf-8")


def description(text):
    """The folded `description:` value of a SKILL.md, as the one line a host reads."""
    fm = re.match(r"^---\n(.*?)\n---\n", text, re.S).group(1)
    block = re.search(r"^description: >\n((?:  .*(?:\n|$))+)", fm, re.M).group(1)
    return " ".join(block.split())


class PortabilityTest(unittest.TestCase):
    def test_no_host_substitutions_or_page_runtime(self):
        forbidden = re.compile(r"CLAUDE_PLUGIN_ROOT|\$ARGUMENTS|argument-hint|AskUserQuestion|render-page|\.html|UNKNOWNS_|hooks active")
        for path in PLUGIN.rglob("*"):
            if path.is_file() and path.suffix != ".png":
                self.assertIsNone(forbidden.search(path.read_text(encoding="utf-8")), path)

    def test_skills_are_self_contained(self):
        # The state at 1.0.1, not a principle: nothing is shared between skills and no skill has
        # a reference file, so each folder holds its body and interface. A skill that gains a
        # reference file changes this set with it (docs/skill-authoring-guide.md).
        for folder in (PLUGIN / "skills").iterdir():
            files = {p.relative_to(folder).as_posix() for p in folder.rglob("*") if p.is_file()}
            self.assertEqual(files, {"SKILL.md", "agents/openai.yaml"}, folder.name)

    def test_old_missing_tool_sentences_stay_out(self):
        # The texts before 1.0.0 shared one missing-tool sentence; since 1.0.0 each text says in
        # its own words what holds without a tool, so the old sentence and its variants stay out.
        for path in (PLUGIN / "skills").glob("*/SKILL.md"):
            text = path.read_text(encoding="utf-8")
            self.assertNotIn(MISSING_TOOL, text, path)
            self.assertNotIn("No file system", text, path)
            self.assertNotIn("No question tool", text, path)

    def test_shipped_sources_hold_no_korean(self):
        # AGENTS.md, Languages: what ships is English. Descriptions have a test of their own;
        # this one reads every shipped source, bodies and agents included.
        hangul = re.compile("[\u1100-\u11ff\u3130-\u318f\uac00-\ud7a3]")
        roots = [ROOT / "skills", ROOT / "claude-code", ROOT / "packaging"]
        paths = [p for root in roots for p in root.rglob("*") if p.is_file() and p.suffix != ".png"]
        paths.append(ROOT / "plugin-manifest.json")
        self.assertGreater(len(paths), 25)
        for path in paths:
            self.assertIsNone(hangul.search(path.read_text(encoding="utf-8")), path.relative_to(ROOT).as_posix())

    def test_shipped_texts_carry_no_date(self):
        # docs/skill-authoring-guide.md, "No time-sensitive information": no skill or
        # agent text carries a date. A year is the part every written date has.
        year = re.compile(r"\b(?:19|20)\d\d\b")
        texts = list((PLUGIN / "skills").glob("*/SKILL.md")) + list((PLUGIN / "agents").glob("*.md"))
        self.assertEqual(len(texts), 13)
        for path in texts:
            self.assertIsNone(year.search(path.read_text(encoding="utf-8")), path)

    def test_agents_inherit_every_tool(self):
        for path in (PLUGIN / "agents").glob("*.md"):
            fm = re.match(r"^---\n(.*?)\n---\n", path.read_text(encoding="utf-8"), re.S).group(1)
            for key in ("tools:", "disallowedTools:", "permissionMode:", "hooks:", "isolation:"):
                self.assertNotIn(key, fm, path)

    def test_descriptions_are_the_short_set(self):
        # Every description is loaded in every conversation, so each stays within 200
        # characters: a label, what the skill is for and its gate. Since 1.0.0 the word
        # "unknowns" starts the unknowns skill and nothing else; a function starts when
        # unknowns runs it or, for the five that have one, on its label. The last sentence
        # of each description is the gate whose effect on what loads was measured
        # (CHANGELOG 1.0.0), so it is pinned here word for word.
        labels = {"blindspot": "blind spot pass", "buy-in": "buy-in doc", "deviation-log": "deviation log",
                  "prototypes": "divergent prototypes", "tweakable-plan": "tweakable plan"}
        paths = sorted((PLUGIN / "skills").glob("*/SKILL.md"))
        self.assertEqual(len(paths), 11)
        for path in paths:
            name = path.parent.name
            text = description(path.read_text(encoding="utf-8"))
            self.assertTrue(text, path)
            self.assertLessEqual(len(text), DESCRIPTION_MAX, path)
            self.assertIn("Use only ", text, path)
            gate = "Use only " + text.split("Use only ", 1)[1]
            if name == "unknowns":
                self.assertEqual(gate, 'Use only when the user calls it by the word "unknowns"; '
                                       'the word used in passing is not a call.', path)
            elif name in labels:
                self.assertEqual(gate, 'Use only on "%s" or when the unknowns skill runs it.' % labels[name], path)
            else:
                self.assertEqual(gate, "Use only when the unknowns skill runs it.", path)

    def test_readme_memory_line_is_the_one_measured(self):
        # The README tip's CLAUDE.md line is the line neg-open-weighty-memory-line-en runs with.
        case = (ROOT / "evals/neg-open-weighty-memory-line-en/prompt.md").read_text(encoding="utf-8")
        line = re.search(r'^append_system_prompt: "(.*)"$', case, re.M).group(1)
        for readme in ("README.md", "README.ko.md"):
            self.assertIn("\n" + line + "\n", (ROOT / readme).read_text(encoding="utf-8"), readme)

    def test_readme_conversation_sentence_is_the_one_measured(self):
        # The sentence a user pastes for one conversation is the sentence
        # neg-open-weighty-pasted-sentence-en runs with; both READMEs print it, the English
        # sentence the 0.13.0 runs used (CHANGELOG 0.13.0), word for word, in a code block.
        case = (ROOT / "evals/neg-open-weighty-pasted-sentence-en/prompt.md").read_text(encoding="utf-8")
        sentence = re.search(r'^append_system_prompt: "(.*)"$', case, re.M).group(1)
        for readme in ("README.md", "README.ko.md"):
            self.assertIn("```\n" + sentence + "\n```", (ROOT / readme).read_text(encoding="utf-8"), readme)

    def test_shipped_text_says_the_cells_in_plain_words(self):
        # Rule 0: the Johari pane names stay in developer documents and the README credit.
        pane = re.compile(r"Johari|\b(?:Open|Blind|Hidden|Unknown)\b(?:\*\*)? (?:cell|pane)|\*\*(?:Open|Blind|Hidden|Unknown)\*\*")
        for path in PLUGIN.rglob("*"):
            if path.is_file() and path.suffix in {".md", ".json", ".yaml"}:
                self.assertIsNone(pane.search(path.read_text(encoding="utf-8")), path)



if __name__ == "__main__":
    unittest.main()
