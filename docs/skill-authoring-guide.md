# Skill authoring guide: Anthropic's best practices applied to this plugin

This file answers one question for whoever changes a skill or agent text here: which of Anthropic's official authoring practices this repository follows, which rule or check enforces each, and which it declines, with the reason. The official pages are [Skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices) (read in its `.md` rendering, since HTML extractors drop its callouts) and the [Agent Skills overview](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview). They were first compared with this repository on 2026-11-03 and read again on 2026-12-08, when all thirteen texts were rewritten against them.

The best-practices page outranks `.claude/rules/skill-writing.md`. If the two disagree, follow the page and change the rules file (owner's ruling 2026-12-08). Rule numbers below are those of that file.

## Contents

- Provenance of the "quiet revision" claim
- Supported models and effort
- Practice-by-practice mapping
- Practices not adopted
- Checklist for a skill change

## Provenance of the "quiet revision" claim

Secondary sources in October 2026 reported the page as newly revised. The page itself has no revision date, and a Wayback Machine capture from 2025-10-16 (launch week of Agent Skills, when it lived at `docs.claude.com`) already holds everything those sources called new: a table of contents for reference files longer than 100 lines, references kept one level deep (with the `head -100` reason), the three degrees of freedom, the checklist to copy, "Always write in third person", testing with Haiku, Sonnet and Opus, three evaluation scenarios, the 500-line body limit and the explicit install command. Read all of it as the original guidance.

Some claims in those sources are not on the page:

| What the sources say | What the page actually says |
|---|---|
| Claude reads about the first 100 lines of a long file to decide whether to load it | It mentions partial reads with `head -100` only for files reached through nested references, and asks for a table of contents in reference files longer than 100 lines. |
| Anthropic now wants instructions trimmed for newer reasoning models | Absent. The per-model questions ask whether Haiku gets enough guidance and whether Opus gets too much explanation. |
| Put the intended model in the YAML frontmatter | Absent. This repository's frontmatter whitelist (`ALLOWED_KEYS` in `tools/package.py`: `name`, `description`, `license`, `metadata`, `compatibility`, `allowed-tools`) has no model key either. |
| Payments and deletions call for low freedom | The page's example is a database migration. Payments and deletions are the sources' own extension. |

## Supported models and effort

The texts are written for one model: **claude-fable-5-2 at effort high** (owner's policy since 1.0.0, 2026-11-28). What was run for the releases from 1.0.0 through 1.0.3 was run on that model in Claude Code. Since 2026-12-08 a run on claude-opus-5-5 at effort high is enough to judge routing or a body, and the record names the model (owner's word; rule 14). Other models and efforts can load the plugin, but nothing is promised for them and the READMEs say so. No release is checked on GPT 6.2 Sol. Records up to 0.17.0 were made under the earlier policy of 2026-11-03 (Claude Opus 5.5 and GPT-6.1 Sol, effort medium) and keep those names.

Why this fits the page: its principle is "Test your Skill with all the models you plan to use it with", and the set of planned models is ours to choose. Its checklist line "Tested with Haiku, Sonnet, and Opus" applies that principle to a skill meant for all three, so here the line becomes the one named model. Running the judging runs on claude-opus-5-5 instead of the named model departs from the principle; the owner made that departure.

The page's per-model questions, as they apply here:

| The page asks | Here |
|---|---|
| Opus: does the skill avoid over-explaining? | Each sentence either belongs to what the text is for, works from or returns, or is a ground for judgment (rule 17). |
| Haiku: is there enough guidance? | Steps fix the order; grounds tell the model how to work inside a step (rules 1 and 2). When a run goes wrong, ask which fact or which order the model was missing and change that once, at its cause (rule 15). |
| Sonnet: is it clear and efficient? | Answered by the two rows above. |

Measuring:

- Both eval runners pin the effort. `evals/run-manual.py` and `evals/run-multiturn.py` pass `--effort high` unless told otherwise (`--effort default` hands the choice back to the CLI) and write the effort into every result. Results from 2026-11-03 through 0.17.0 ran at medium and older ones at the CLI default, so figures across those boundaries are not comparable.
- Both runners keep runs away from the signed-in account: every `claude` call starts in a new, empty `CLAUDE_CONFIG_DIR` with account connectors switched off (since 2026-11-17; `evals/README.md`, path B).
- No measurement covers a user on another model or effort.

How many runs (owner, 2026-11-03 and 2026-12-02: fewer runs; a run sizes a decision and does not prove completeness). Before any run, write down what result keeps the change and what result sends it back. Tell the owner the price and the time, run only on his approval, and drop any run whose result could not change the decision (rule 14).

| What is being judged | What it takes |
|---|---|
| An edit to wording that leaves behaviour as it was | No run; go through the entire word-diff. |
| An edit that may change what a text returns, or when it applies | A paired run: the text before the change and the text after it, three runs each on the same task, read by someone who did not make the change (rule 14; the agent's design, which the owner picked from its options on 2026-12-08). claude-opus-5-5 at effort high is enough. |
| A restatement of a whole text or section in new sentences, made on the owner's word for it | A review of conditions, not a paired run: a paired run checks the lines a change targets, and a restatement targets none. Running old and new text on the skill's cases stays possible if the owner orders it. Someone other than its writer sets the new text against the old one, condition by condition, and reads it again after every round of fixes until a pass finds nothing new (rules 14 and 16). Any condition found added, dropped or changed goes to the owner: if he says to put it back, it is put back; if he keeps the change, it becomes a change of the row above and gets its paired run. Until it is run, the text counts as not run. The 2026-12-08 rewrite was judged this way, on the owner's word. |
| A fault a run shows | Change it once, at its cause (rule 15), and judge that change by the rows above; or leave it and report it. |
| A description, even one word | The routing cases rule 14 lists for that skill or agent, one run each. A case that misses gets two more runs, and two misses in three is a routing miss. claude-opus-5-5 at effort high is enough (owner's word, 2026-12-08), and the record names the model. |
| A release | Whatever its changes require under the rows above. Running the whole eval suite has not been a release condition since 1.0.0. |
| Review of a changed text | One reviewer who did not write the change, once; the same reviewer reads each fix once more (rule 16). A restated text is reviewed as its row says. |

## Practice-by-practice mapping

Each practice has a status: **covered** (a rule or check here already does it), **adopt** (taken on here), **n/a** (does not apply to a plugin made only of instructions), **watch** (to be taken on if a failure shows the need).

### Format limits

| Practice | Status | Where |
|---|---|---|
| `name` at most 64 characters, lowercase letters, digits and hyphens | covered | `tools/package.py` |
| `name` free of the reserved words `anthropic` and `claude` | covered | `tools/package.py` (since 2026-11-03); the name pattern already rules out XML tags |
| `description` 1 to 1,024 characters | covered | `tools/package.py`. The repository's own ceiling is 200 characters (rule 18, owner's ruling 2026-11-12), which `tests/test_portability.py` and `tests/test_skill_descriptions.py` enforce. |
| `description` without XML tags | covered | The packager refuses `<` and `>` in it (since 2026-11-03) |
| `SKILL.md` body under 500 lines | covered | `tools/package.py` (`SKILL_BODY_MAX_LINES`, since 2026-11-03). The longest file, `unknowns`, had 115 lines with its frontmatter at 1.1.0, one line per paragraph or list item. |
| Claude Code cuts `description` plus `when_to_use` at 1,536 characters | covered | The 1,024 limit is already tighter. |

### Structure

| Practice | Status | Note |
|---|---|---|
| Progressive disclosure through reference files | not used | Every `SKILL.md` is complete in itself, and skills share no files (AGENTS.md). Having no reference file is the state of the texts, not a principle: nothing has yet been worth moving out (audit below). |
| References one level deep from `SKILL.md` | covered by design | There are no reference files. One that is added is linked from `SKILL.md` only, and `tests/test_portability.py` and `tests/test_skill_descriptions.py`, which hold the current file set, change with it. |
| Table of contents in reference files over 100 lines | n/a | Applies once a reference file exists. This guide has one. |
| Forward slashes in paths | covered | No backslash path appears in a skill or agent. |
| Fully qualified tool names (`Server:tool`) | covered | A text refers to an agent by its bare name (`unknowns-scout`, `independent-reviewer`), and Claude Code shows it with the plugin prefix (`unknowns:unknowns-scout`, `unknowns:independent-reviewer`). |
| Utility scripts, "solve, don't defer", package dependencies | n/a | Nothing executable ships. A text covers the cases where no agent can start or no file can be written with a sentence of its own about what then holds (rule 3). |

### Reference-file audit (2026-11-03, looked at again 2026-12-06)

The page moves content out of `SKILL.md` for two reasons: the body nears 500 lines, or a part is needed only in some tasks ("Pattern 3: Conditional details") and is better read only then. The audit measured the 0.13.x bodies (about 9,300 words in all, the longest about 1,800 tokens, each loaded only when its skill runs), listed their conditional parts, and found that moving even the largest would save about 200 tokens a run. Its table of parts and word counts describes texts that no longer exist; it is in this file at commit `400af13`, together with the record of the read-back paragraph it kept through 0.17.0 (owner ruling 2026-11-13 and the runs behind it; 1.0.0 took the paragraph out of the bodies on the owner's decision of 2026-11-28, and the read-back is now the README's Scenario A line).

The verdict, to move nothing, rests on three grounds that still hold:

- **A conditional branch is where a link gets skipped.** The page itself names missed connections, a model not following a reference, as a failure to watch for. A skipped link fails without a sign, and it fails in exactly the branch the moved content was for.
- **Compaction keeps `SKILL.md` and not what was read later.** After compaction Claude Code re-attaches an invoked skill's `SKILL.md` (its first 5,000 tokens), while a reference file read through a tool is summarised like any other tool result. Parts used late in a long session would be the first to go.
- **Not every run has a file tool.** The host hands over `SKILL.md` directly, but opening a reference file takes a tool, and each skill must still finish without one.

On 2026-12-06 reference files and `scripts/` were weighed again against the 1.0.1 bodies (`IMPLEMENTATION_NOTES.md`, 2026-12-06): almost no sentence could be replaced by a script, a script cannot shorten a body that must work where nothing runs, and the parts read only on some runs (the hand-offs to an agent and the sections `unknowns` uses to carry a task through) were left in place. No skill gained either.

Look again when a body passes about 300 lines or a single conditional part grows past about 500 words.

### Degrees of freedom

The page sets freedom by how fragile and how variable a task is. The tasks here are open fields in its terms: many ways work and the right one depends on the case. Steps therefore name stages and the condition for moving on, and leave the method within each stage to judgment:

| Freedom | Covers | Written as |
|---|---|---|
| High | How the work inside a step is done: the search, the number and form of questions, the spread of candidates, the function `unknowns` picks | The model decides, using the grounds under `## What bears on your judgment`. |
| Medium, ordered | Order where it matters: the user's account before the search, the versions before the questions, every answer before any grading | Numbered steps under `## Steps` (rule 2). |
| Medium | What is returned: the labels for whose a thing is (the user's, yours, undecided) and how a fact is known (read, ran, inferred, general knowledge, not checked, unsettled), what a prompt or plan must carry, when a function is finished | Written as conditions on the very sentence that produces each thing (rule 3). |
| Low | The gate of each description | One exact sentence, pinned by a test (rule 18). |

A number is written only with the ground for it (rule 2). Counts the pre-1.0 texts fixed, such as at most four questions or six quiz questions, have been the model's to judge since 1.0.0. Graders that judged nothing but such a count carry `weight: 0`; graders that judged a count together with a result lost the count on 2026-12-03 and stay scored (`evals/README.md`, "The sort of the graders").

### Workflows and feedback loops

| Practice | Status | Note |
|---|---|---|
| Clear sequential steps | adopted 2026-12-08 | Rule 2 puts order that matters into numbered steps under `## Steps`; each step names a stage and the condition for going on, never a count. Until 1.0.3 the texts had no steps at all. |
| A checklist the model copies into its reply and ticks off | not used | The page suggests this for workflows that are especially complex. The longest sequence here, `unknowns` carrying a task through, spans many replies, and a ticked list in each of them would compete with the result. |
| Go back to an earlier step when a check fails | covered where the check brings outside evidence | The independent-reviewer agent, and the labels blindspot and the scout attach to how each fact is known. A loop in which the model only rereads what it wrote brings no new evidence, so none is added. |
| Plan, validate, execute with a script | n/a | There are no scripts. |

### Descriptions

| Practice | Status | Note |
|---|---|---|
| Say what the skill does and when to use it, with key terms | covered | Descriptions are built by rule 18: the name the user knows the skill by, what it is for, and the gate as its last sentence, in 200 characters or fewer. Only the description of `unknowns` quotes the word "unknowns"; five functions quote a label. `scripts/skill-descriptions.json` holds identical copies, used by the single-skill upload zips. |
| Third person | adopted 2026-12-08 | The descriptions of four skills that addressed the model as "you" (unknowns, blindspot, interview, reference) now say "the AI", and the reviewer agent's "of yours" became "the caller's" (rule 18). Gates did not change. Their routing cases were run afterwards on claude-opus-5-5 at effort high and showed no miss the change brought in (`CHANGELOG.md`, 1.1.0). |
| Specific rather than vague | covered | Owner's ruling 2026-10-28: descriptions are not made "pushier". |

### Content

| Practice | Status | Note |
|---|---|---|
| Only what the model does not already know | covered | Rules 6 and 17. |
| No time-sensitive information | covered | No skill or agent text carries a date. |
| One term per concept | covered | Rule 9 gives each thing one name across all thirteen texts. Before 2026-12-08 several names coexisted (departure beside deviation, two names for the done criteria, three for undecided). |
| One default rather than a menu | covered | Each text returns one stated thing; where the way is open it gives grounds, not a list of options. |
| Concrete examples; templates only as strict as needed | covered | Examples stay short and are never taken from a case that judges the text (rule 6). Labels are fixed while layout is free. Only deviation-log has a template: its entry layout, shown in a code block and marked as a default. |

### Evaluation

| Practice | Status | Note |
|---|---|---|
| At least three evaluations per skill | covered, with a limit | Every skill has single-turn cases in `evals/`, and nine have multi-turn cases too. All were written against the pre-1.0 texts; their graders were re-sorted for 1.0.0 (2026-12-02, revised 2026-12-03), and the suite has not been run as a whole since. Which graders still judge a result is in `evals/README.md`. The tasks and keys used to judge 1.0.0 are kept outside the repository (`docs/handoff.md`). |
| A baseline without the skill | covered | `--arm` in `evals/run-manual.py`. It compares with and without the plugin, not one plugin version with another; the owner does not run version comparisons. |
| Claude A writes, Claude B uses, watch and refine | covered | What goes wrong is taken from runs of the text, read by someone other than its author (rule 14). |
| Test with real usage | covered | The owner's checks on real surfaces are recorded in the handoff. |

## Practices not adopted

- **Testing on Haiku and Sonnet.** The model policy above takes its place.
- **Stronger wording ("MUST filter") to make a rule stand out.** The page offers it as one possible refinement. Emphasis draws attention away from the grounds (rule 10). When a condition is missed, it is moved next to what it conditions (rule 3) or its reason is added.
- **Guard prose around fragile steps.** Rule 17: a user who needs enforcement builds it into their own harness.
- **A checklist to copy and tick off.** For the reason under "Workflows and feedback loops".
- **Gerund names** (`processing-pdfs`). The page only says "consider". The names are how users call the functions (`/unknowns:quiz`), and the rename test pins them; renaming would break users' habits with no routing gain.
- **Reference files.** None so far, for the reasons of the audit above.

## Checklist for a skill change

1. Read `.claude/rules/skill-writing.md`, and grep `tests/` for any phrase the edit touches (rule 13).
2. The body stays below 500 lines, needs no other file, and keeps the parts of rule 1. A new step needs an order that matters; a new ground needs to change what the model would do (rules 2 and 6).
3. If the description changes, keep its gate word for word unless the gate is the thing being changed, stay within 200 characters with no XML tags (rule 18), and make the same change in `scripts/skill-descriptions.json`.
4. Place each new condition, with its reason, at the sentence that makes what it conditions (rule 3).
5. Run `python3 tools/package.py`, `python3 tools/package.py --check`, the unit tests and both `claude plugin validate --strict` commands.
6. Judge the change by the table under "Supported models and effort": read the word-diff, or, on the owner's approval, run the text before and after the change on its task; for a description, run the routing cases of rule 14 once each.
7. One reader who is not the change's author reviews it once (rule 16); the release's records say what went unrun.
