# Skill authoring guide: Anthropic's best practices applied to this plugin

This file answers one question for whoever changes a skill or agent text here: which of Anthropic's official authoring practices this repository follows, which rule or check enforces each, and which it declines, with the reason. The official pages are [Skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices) (read in its `.md` rendering, since HTML extractors drop its callouts) and the [Agent Skills overview](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview). They were last read against this repository on 2026-12-08.

The best-practices page outranks `.claude/rules/skill-writing.md`. If the two disagree, follow the page and change the rules file (owner's ruling 2026-12-08), except for the model a judging run uses, which the owner ruled ("Supported models and effort"), and the practices listed under "Practices not adopted". Rule numbers below are those of that file.

## Contents

- Provenance of the "quiet revision" claim
- Supported models and effort
- Practice-by-practice mapping
- Practices not adopted
- Checklist for a skill change

## Provenance of the "quiet revision" claim

Secondary sources in October 2026 reported the page as newly revised, but a Wayback Machine capture from 2025-10-16 (launch week of Agent Skills, at `docs.claude.com`) already holds everything they called new, so read all of it as the original guidance. Four of their claims are not on the page: that Claude reads about the first 100 lines of a long file to decide whether to load it (the page mentions `head -100` only for files reached through nested references), that instructions should be trimmed for newer reasoning models, that the intended model goes in the frontmatter (`ALLOWED_KEYS` in `tools/package.py` has no model key either), and that payments and deletions call for low freedom (the page's example is a database migration).

## Supported models and effort

The texts target one model, **claude-opus-5-6 at effort high**, since the owner's request of 2026-12-25, and routing and bodies are judged on it; the record names the model and effort (rule 14). They were first written for claude-fable-5-2 at effort high and judged on claude-opus-5-5 at effort high until then. Opus 5.6's default effort is medium, so a user who sets nothing gets medium, not the target. No other model or effort is checked or promised, and the READMEs say so.

Why this fits the page: its principle is "Test your Skill with all the models you plan to use it with", and the set of planned models is ours to choose. Its checklist line "Tested with Haiku, Sonnet, and Opus" applies that principle to a skill meant for all three, so here the line becomes the one named model. From 2026-12-08 to 2026-12-25 judging runs used a model other than the named one, a departure the owner made; now they are the same.

The page's per-model questions, as they apply here:

| The page asks | Here |
|---|---|
| Opus: does the skill avoid over-explaining? | Each sentence is held against the plain request: what the model does without the text is not written into it (rule 6). Eight of the eleven texts were cut to that on 2026-12-26, from about 12,400 words to about 5,800 (blindspot, buy-in and interview keep their texts of 1.1.4), on runs beside the plain request and the released texts (`IMPLEMENTATION_NOTES.md`). |
| Haiku: is there enough guidance? | Not a question for the one model named here. When a run goes wrong, ask what the model was missing and change that once, at its cause (rule 15). |
| Sonnet: is it clear and efficient? | Answered by the two rows above. |

How the runners pin the model and effort and keep runs out of the signed-in account is in `evals/README.md`. No measurement covers a user on another model or effort.

Which check a change needs (reading the diff, a review of its conditions, or a run) and the conditions on any run are rule 14's; the review is rule 16's, and a fault a run shows is handled by rule 15. A run sizes a decision and does not prove completeness (owner, 2026-11-03 and 2026-12-02: fewer runs). A release needs whatever its changes require; running the whole eval suite has not been a release condition since 1.0.0.

## Practice-by-practice mapping

Each practice has a status: **covered** (a rule or check here already does it), **adopt** (taken on here), **n/a** (does not apply to a plugin made only of instructions), **watch** (to be taken on if a failure shows the need).

### Format limits

| Practice | Status | Where |
|---|---|---|
| `name` at most 64 characters, lowercase letters, digits and hyphens | covered | `tools/package.py` |
| `name` free of the reserved words `anthropic` and `claude` | covered | `tools/package.py`; the name pattern already rules out XML tags |
| `description` 1 to 1,024 characters | covered | `tools/package.py`. The repository's own ceiling is 200 characters (rule 18), which `tests/test_portability.py` and `tests/test_skill_descriptions.py` enforce. |
| `description` without XML tags | covered | The packager refuses `<` and `>` in it |
| `SKILL.md` body under 500 lines | covered | `tools/package.py` (`SKILL_BODY_MAX_LINES`). Bodies are far below the limit (the longest, blindspot, 96 lines with its frontmatter, one line per paragraph or list item). |
| Claude Code cuts `description` plus `when_to_use` at 1,536 characters | covered | The 1,024 limit is already tighter. |

### Structure

| Practice | Status | Note |
|---|---|---|
| Progressive disclosure through reference files | not used | Every `SKILL.md` is complete in itself, and skills share no files (AGENTS.md). Having no reference file is the state of the texts, not a principle: nothing has yet been worth moving out (audit below). |
| References one level deep from `SKILL.md` | covered by design | There are no reference files. One that is added is linked from `SKILL.md` only, and `tests/test_portability.py` and `tests/test_skill_descriptions.py`, which hold the current file set, change with it. |
| Table of contents in reference files over 100 lines | n/a | Applies once a reference file exists. This guide has one. |
| Forward slashes in paths | covered | No backslash path appears in a skill or agent. |
| Fully qualified tool names (`Server:tool`) | does not apply | The practice is for MCP tools, and no text names one. A text refers to an agent by its bare name (`unknowns-scout`, `independent-reviewer`), and Claude Code shows it with the plugin prefix (`unknowns:unknowns-scout`, `unknowns:independent-reviewer`). |
| Utility scripts, "solve, don't defer", package dependencies | n/a | Nothing executable ships. A text covers the cases where no agent can start or no file can be written with a sentence of its own about what then holds (rule 3). |

### Reference-file audit

The page moves content out of `SKILL.md` when the body nears 500 lines or a part is needed only in some tasks ("Pattern 3: Conditional details"). The audits of 2026-11-03 (its table is in this file at commit `400af13`) and 2026-12-06 (`IMPLEMENTATION_NOTES.md`, which also weighed `scripts/`) moved nothing, on three grounds that still hold:

- **A conditional branch is where a link gets skipped.** The page itself names missed connections, a model not following a reference, as a failure to watch for. A skipped link fails without a sign, and it fails in exactly the branch the moved content was for.
- **Compaction keeps `SKILL.md` and not what was read later.** After compaction Claude Code re-attaches an invoked skill's `SKILL.md` (its first 5,000 tokens), while a reference file read through a tool is summarised like any other tool result. Parts used late in a long session would be the first to go.
- **Not every run has a file tool.** The host hands over `SKILL.md` directly, but opening a reference file takes a tool, and each skill must still finish without one.

Look again when a body passes about 300 lines or a single conditional part grows past about 500 words.

### Degrees of freedom

The page sets freedom by how fragile and how variable a task is. The tasks here are open fields in its terms: many ways work and the right one depends on the case. Steps therefore name stages and, where there is one, the condition for moving on, and leave the method within each stage to judgment:

| Freedom | Covers | Written as |
|---|---|---|
| High | How the work is done: the search, the number and form of questions, the spread of candidates, the function `unknowns` picks | The model decides; the text says where to look that it does not look by itself. |
| Medium, ordered | Order where it matters: the list in the first reply, the versions before the questions, a fault in the work before the quiz | In the sentence it governs; numbered in `unknowns` for a task carried through (rule 2) and in the three texts that keep the form of 1.1.4. |
| Medium | What is returned: whose a thing is and how it is known, said in ordinary words; what a prompt or plan must carry | Conditions under `## What the user gets`, on the sentence that produces each thing (rule 3). |
| Low | The gate of each description | One exact sentence, pinned by a test (rule 18). |

A number is written only with the ground for it (rule 2). Counts the pre-1.0 texts fixed, such as at most four questions or six quiz questions, have been the model's to judge since 1.0.0.

### Workflows and feedback loops

| Practice | Status | Note |
|---|---|---|
| Clear sequential steps | adopted | Rule 2: an order that matters stands in the sentence it governs, and as numbered steps where a text has a sequence of its own (`unknowns`, a task carried through). |
| A checklist the model copies into its reply and ticks off | not used | The page suggests this for workflows that are especially complex. The longest sequence here, `unknowns` carrying a task through, spans many replies, and a ticked list in each of them would compete with the result. |
| Go back to an earlier step when a check fails | covered where the check brings outside evidence | The independent-reviewer agent, and how each fact is known, which blindspot and the scout say of every finding. A loop in which the model only rereads what it wrote brings no new evidence, so none is added. |
| Plan, validate, execute with a script | n/a | There are no scripts. |

### Descriptions

| Practice | Status | Note |
|---|---|---|
| Say what the skill does and when to use it, with key terms | covered | Descriptions are built by rule 18: the name the user knows the skill by, what it is for, and the gate as its last sentence, in 200 characters or fewer. Only the description of `unknowns` quotes the word "unknowns"; five functions quote a label. `scripts/skill-descriptions.json` holds identical copies, used by the single-skill upload zips. |
| Third person | adopted | Descriptions call the model "the AI" and the user "the user" (rule 18). |
| Specific rather than vague | covered | Owner's ruling 2026-10-28: descriptions are not made "pushier". |

### Content

| Practice | Status | Note |
|---|---|---|
| Only what the model does not already know | covered | Rules 6 and 17. |
| No time-sensitive information | covered | No skill or agent text carries a date (`tests/test_portability.py` refuses a year in any of the thirteen). |
| One term per concept | covered | Rule 9 gives each thing one name across all thirteen texts. |
| One default rather than a menu | covered | Each text returns one stated thing; where the way is open the model finds it. |
| Concrete examples; templates only as strict as needed | covered | Examples stay short and are never taken from a case that judges the text (rule 6). No text holds a template: what an entry of the deviation record must say is one sentence. |

### Evaluation

| Practice | Status | Note |
|---|---|---|
| At least three evaluations per skill | covered, with a limit | Every skill has single-turn cases in `evals/`, and nine have multi-turn cases too. All were written against the pre-1.0 texts, and the suite has not been run as a whole since. Which graders still judge a result: `evals/README.md`. The tasks and keys used to judge 1.0.0 are kept outside the repository (`docs/handoff.md`). |
| A baseline without the skill | covered | `--arm` in `evals/run-manual.py`, and since 2026-12-26 the terms of rule 14's row for a text that is cut: the plain request, the released text and the new one side by side, on cases none of them was written from. The owner does not run comparisons between releases for their own sake. A paired run for one change (rule 14) is a different thing: it sets the text before that change beside the text after it. |
| Claude A writes, Claude B uses, watch and refine | covered | What goes wrong is taken from runs of the text, read by someone other than its author (rule 14). |
| Test with real usage | covered, with a limit | The owner's install checks on real surfaces are recorded in the handoff, the last of them on 1.0.0; they record that the plugin installs and its main skill starts, not use. |

## Practices not adopted

The owner approved these six on 2026-12-22. Adding one needs the owner's word.

- **Testing on Haiku and Sonnet.** The model policy above takes its place.
- **Stronger wording ("MUST filter") to make a rule stand out.** The page offers it as one possible refinement. Emphasis draws attention away from the rest, as rule 10 says of bold. When a condition is missed, it is moved next to what it conditions (rule 3) or its reason is added.
- **Guard prose around fragile steps.** Rule 17: a user who needs enforcement builds it into their own harness.
- **A checklist to copy and tick off.** For the reason under "Workflows and feedback loops".
- **Gerund names** (`processing-pdfs`). The page only says "consider". The names are how users call the functions (`/unknowns:quiz`); renaming would break users' habits with no routing gain. (`tests/test_renamed_skills.py` keeps four retired names from returning and holds the three names they became; it does not pin the other eight.)
- **Reference files.** None so far, for the reasons of the audit above.

## Checklist for a skill change

1. Read `.claude/rules/skill-writing.md`, and grep `tests/` and `evals/` for any phrase the edit touches (rule 13): eval graders quote body sentences word for word.
2. The body stays below 500 lines, needs no other file, and keeps the parts of rule 1. A sentence that is added says something the plain request was seen to miss (rule 6), and an order stands in the sentence it governs (rule 2).
3. If the description changes, keep its gate word for word unless the gate is the thing being changed, stay within 200 characters with no XML tags (rule 18), and make the same change in `scripts/skill-descriptions.json`.
4. Place each new condition, with its reason, at the sentence that makes what it conditions (rule 3).
5. Run the commands in `AGENTS.md` ("Commands"); the unit tests run both eval runners' `--verify`.
6. Judge the change as rule 14 says: read the word-diff, or have its conditions reviewed, or, on the owner's approval, run the text before and after the change on its task; for a description, run the routing cases of rule 14 once each.
7. One reader who is not the change's author reviews it once (rule 16); the release's records say what went unrun.
