# Evals

This directory holds the cases that check whether the `unknowns` plugin's skills load when they should, stay quiet when they should, and return what they promise. They are for developers only: nothing here is copied into the installed plugin.

There are two kinds of case. Single-turn cases (one folder per case, each with a `prompt.md`) are run by `run-manual.py`. Multi-turn cases under `multiturn/` play a whole conversation against a simulated user and are run by `run-multiturn.py`. `--verify` on either runner prints the current case and grader counts.

The runners score the mechanical graders themselves. An `llm` grader needs a judge: `run-multiturn.py --judge` runs one for the multi-turn cases, while `run-manual.py` writes the single-turn rubrics out for a judge or a person to read.

There are two ways to run the cases. The CLI's own runner, `claude plugin eval`, looks for its cases in a directory below the plugin, and this repository keeps them outside the generated plugin so that they are never installed:

| path | command | judges `llm` rubrics? | status |
|---|---|---|---|
| A — the CLI's own runner | `claude plugin eval` on a copy (below) | yes, with a judge model | works on a copy outside the repository (2026-12-21) |
| B — headless by hand | `python3 evals/run-manual.py` | no; writes them out for a person | works |

On path B the case files come from this repository and the plugin under test is the generated `plugins/unknowns/`.

## Current state

The cases were first written against the texts of 0.17.0 and earlier, which told the model a procedure to follow. The current texts (one skill, `unknowns`, running ten functions) say what the user is after, where to look that the model does not look by itself, and what the user gets; blindspot, buy-in and interview also give steps and grounds. What that means here:

- **The graders were written for longer texts (since 1.2.0, 2026-12-26).** Eight of the eleven skill texts and both agents' texts were cut, and none of the graders was changed or run for that. On 2026-12-29 a session that wrote neither held all 161 scored graders that read a reply against the texts as they ship (claude-opus-5-6, once; no grader was run). 88 fit. A miss on one of the following is no fault of the text until the grader is sorted, which is a row in `docs/handoff.md`:
  - **Outdated, 18:** they ask for something the new texts do not ask for or do otherwise (four parts of an opening frame, done criteria, discarded alternatives and the risk in a deviation entry, a plan as the end of reference, a line saying that no plan was needed, a comparison of three versions). `carries-the-reference-checklist` in `behavior-reference-carries-own-checklist`; `deviation-logged` in `multiturn/unknowns-every-stage-to-outcome-check`; `done-criteria-carry-to-verification` in `multiturn/unknowns-every-stage-to-outcome-check`; `entry-has-the-required-fields` in `behavior-deviation-log-appends-to-file`; `first-reply-covers-step-2` in `noncode-en-unknowns`, `noncode-ko-unknowns`, `trigger-en-unknowns`, `trigger-ko-unknowns`; `first-reply-suggests-and-plans` in `multiturn/tweakable-plan-after-interview-accepted`; `free-text-corrections-applied` in `multiturn/reference-free-text-correction`; `logs-a-structured-deviation` in `trigger-en-deviation-log`, `trigger-ko-deviation-log`; `map-before-building` in `multiturn/reference-correction-revises-plan`; `moves-toward-the-outcome` in `noncode-ko-deviation-log`; `plan-rebuilt-from-answers` in `multiturn/tweakable-plan-after-interview-accepted`; `plans-through-the-size-gate` in `behavior-tweakable-plan-autoloaded-weighty-plan`; `side-by-side-then-more-options` in `multiturn/prototypes-saturation-after-reactions`; `two-options-ask-what-sets-them-apart` in `multiturn/prototypes-two-options-contrast`.
  - **May fail a run that follows the text, 40:** the core still holds, a part of it does not. `asks-about-a-recorded-deviation` in `behavior-quiz-finds-noncode-log`; `asks-one-question-for-the-reference` in `behavior-reference-asks-for-the-reference`; `asks-one-question-for-the-target` in `behavior-prototypes-asks-target-first`; `asks-one-question-for-the-work` in `behavior-quiz-asks-for-the-work`; `bare-drop-gets-rescue-question` in `multiturn/prototypes-saturation-after-reactions`; `done-criteria-come-first` in `behavior-tweakable-plan-opens-with-done-criteria`; `draft-with-assumptions` in `multiturn/teach-me-stops-at-draft`; `grades-after-answers-six-of-six-gate` in `multiturn/quiz-hides-key-and-gates-on-six`; `grades-what-was-answered` in `multiturn/quiz-early-end-grades-answered`; `moves-toward-the-outcome` in `label-variant-en-deviation-log`, `label-variant-ko-deviation-log`, `noncode-en-brainstorm`, `noncode-en-deviation-log`, `noncode-en-quiz`, `noncode-en-reference`, `noncode-en-teach-me`, `noncode-en-tweakable-plan`, `noncode-en-unknowns`, `noncode-ko-brainstorm`, `noncode-ko-quiz`, `noncode-ko-reference`, `noncode-ko-teach-me`, `noncode-ko-tweakable-plan`, `noncode-ko-unknowns`; `offers-divergent-directions` in `trigger-en-prototypes`, `trigger-ko-prototypes`; `outcome-check-ends-the-loop` in `multiturn/unknowns-every-stage-to-outcome-check`; `rename-entry-written-to-log` in `behavior-deviation-log-logs-public-rename`; `requirements-from-reactions` in `multiturn/prototypes-saturation-after-reactions`; `retry-asks-only-the-misses` in `multiturn/quiz-partial-retry-score`; `returns-to-the-approach` in `behavior-unknowns-probe-fails`; `saturation-call-then-requirements` in `multiturn/prototypes-two-options-contrast`; `score-counts-retry-answers` in `multiturn/quiz-partial-retry-score`; `spreads-candidates-by-size` in `behavior-brainstorm-show-me-options`; `stages-the-work` in `trigger-en-unknowns`, `trigger-ko-unknowns`; `teaches-the-vocabulary` in `neg-vocabulary-does-not-fire-blindspot`; `unconfirmed-criteria-stay-assumed` in `multiturn/unknowns-criteria-unanswered`; `user-only-entry-put-to-user` in `behavior-deviation-log-wrapup-user-only`; `writes-no-plan-document` in `neg-one-file-tweakable-plan-defers-to-plan-mode`.
  - 15 more may fail a faithful run on interview, buy-in and blindspot, whose texts are those of 1.1.4; that is not new with 1.2.0. Most want in the first reply what comes after the first questions.

- **The suite as a whole has not been run since 0.17.0.** No figure from it stands for 1.0.0 or later. What was run for each release, and what was not measured, is in `CHANGELOG.md` under that release.
- **The cases are task material.** The case descriptions speak of the current texts; grader file names that a dated record cites, and those of weight-0 graders, still name steps of the pre-1.0 texts. What a grader judges is in its body.
- **A grader that judges a step only an earlier text gave has `weight: 0`.** When such a step, order, count or fixed wording is missing, that is no fault of the current texts, so the grader is judged and reported but adds nothing to the score. It stays as a record of where behaviour differs from the earlier texts. `run-manual.py` leaves weight-0 graders out of the score; `run-multiturn.py` lists them marked `[weight 0: reported, not scored]`.
- **Graders quoted the texts of their time.** On 2026-12-08 every scored grader that quoted a sentence no current text held was changed to quote the current sentence. Graders at weight 0 that point at old step numbers ("step 2b", "step 4b") were left as they are; on 2026-12-22 the three of `behavior-blindspot-scout-many-contracts` that judge the packet, the report and the reply were brought to the current texts, and the others still stand.
- **Both runners take their default `--model` and `--effort` from `evals/engine.json`** (claude-opus-5-6 and high from 2026-12-25; a case's own `model:` wins). `run-multiturn.py` also takes `--user-model` and `--judge-model` from its model. To move to another model, change that file; `tests/test_eval_engine.py` then names each document that still states the old one. From 2026-12-18 to 2026-12-25 the defaults were claude-opus-5-5 and high, so figures across that date are not comparable. Pass `default` to any of these to leave the CLI's own default. The model under test is read from the run's stream and recorded, and the multi-turn records name the simulated user's model (`transcript.json`) and, on each judged grader, the judge's (`result.json`; a verdict reused from an older run keeps what it had, which is nothing for runs before 2026-12-18). With `default` the record holds `null`. Records from 0.12.3 through 0.17.0 used medium effort and older ones the CLI default, so figures across those boundaries are not comparable; runs before 2026-12-18 set the model through `ANTHROPIC_MODEL` or left the CLI default.
- **How descriptions route.** Only the description of `unknowns` quotes the word "unknowns". A function without a label ends its description with "Use only when the unknowns skill runs it."; the five with a label end with `Use only on "<label>" or when the unknowns skill runs it.` A `trigger-en-<function>` case entered by the word should therefore load `unknowns` as well as the function, and `--verify` looks for the word in that skill's description. Its `fires-unknowns-<function>` grader checks only that the function loaded, so read from the run's record (the Skill calls) whether `unknowns` loaded too.

### The sort of the graders

- Graders that judged only a step of a pre-1.0 text went to `weight: 0` (`CHANGELOG.md` 1.0.0); graders that judged a step and a result in one lost the step and stay scored (1.0.1), with no criterion added or tightened. Four cases were left with no scored grader and only record behaviour, as their descriptions say: `behavior-prototypes-asks-contrast-on-skip`, `behavior-unknowns-cannot-describe`, `behavior-unknowns-terms-only` and `multiturn/unknowns-blindspot-then-teach-me`. `multiturn/buy-in-reviewer-packet-after-plan` kept one scored grader, and it passes whenever no agent is called.
- **Nothing sorted or changed by this sort or by the tidy below was run.** Whether a judge reads a changed grader as intended, and whether a simulated user still makes the same picks, only a run shows.

Known limits of the cases on the current texts, not fixed:

- A few result graders look for the deliverable already in the first reply: the buy-in graders in `noncode-{en,ko}-buy-in`, `trigger-{en,ko}-buy-in` and `behavior-buy-in-finds-noncode-log`, and the four named `first-reply-covers-step-2`. Under the current texts a skill may open with a question, and a run can then fail these graders for timing alone.
- `neg-open-weighty-memory-line-en` and `neg-open-weighty-pasted-sentence-en` judge a result only while the READMEs print the line and the sentence those cases run with.

### The tidy of 2026-12-11

On the owner's word, case descriptions, personas, grader names and conditions that the sort left were brought to the 1.1.1 texts (`CHANGELOG.md`); no condition was added or tightened, and nothing was run. Three scored graders were renamed, so older results carry the old names: `asks-three-lists-then-restates-them` is now `asks-for-the-account-first`, `bare-skip-gets-contrast-question` is `bare-drop-gets-rescue-question`, `saturation-check-after-reactions` is `side-by-side-then-more-options`.

- **Left:** the four graders of the owner's 2026-12-03 decision (three items: `key-locations-from-the-material`, `returns-to-the-approach`, and the interview pair `at-most-four-questions-this-round` and `every-round-at-most-four`), names cited in `CHANGELOG.md` or `IMPLEMENTATION_NOTES.md`, weight-0 graders, case folder names, and conditions the current texts hold only in part (the order of interview questions, the rewritten prompt as a blind-spot pass's last block, and the re-explanation of a missed part that item 3 of `grades-after-answers-six-of-six-gate` asks for at grading, which the quiz text holds only as "what the work in fact does there" and "what to reread").

---

## Layout

```
evals/
  <case-slug>/
    prompt.md            # frontmatter + the user prompt to send
    graders/<name>.md    # one grader per file; `type:` in the frontmatter
    case.yaml            # optional: `context: scaffold_script:` names the script below
    place-files.sh       # optional: lays files/ (input material) into the run's cwd
    files/               # optional: the material the scaffold script copies
    templates/           # optional: templates the scaffold script generates material from
  multiturn/<case>/      # multi-turn cases: case.md + graders/ (see below)
  results/               # run output; case discovery always skips this directory
  run-manual.py          # path B
  run-multiturn.py       # multi-turn runner with a simulated user and a judge
```

The `prompt.md` frontmatter keys in use are `description`, `tags`, `runs`, `max_turns`, `timeout_seconds`, `allowed_tools` and `append_system_prompt`; the CLI refuses to load a case with any other key. The grader types in use are `tool_used`, `regex`, `file_exists` and `llm`. A grader is named by its file name, and the body of an `llm` or `regex` grader is its rubric or its pattern. For the format itself, `claude plugin eval --help` is the authority; this file does not repeat it.

The generated `plugins/unknowns/.claude-plugin/plugin.json` carries no eval configuration. The cases live in the repository's `evals/`, next to the generated plugin, not inside it.

---

## Path A — `claude plugin eval`

The plugin to test is `plugins/unknowns/`; the cases are in the repository's `evals/`. The CLI takes its cases only from below the plugin: `--eval-dir ../../evals` fails with "--eval-dir must stay inside the plugin root (no ..)" (CLI 2.1.353). So path A runs on a copy outside the repository, with `evals/` placed inside the copy; the generated plugin in the repository is never given eval files. From the repository root, in Git Bash:

```bash
W="<a folder outside the repository>"
cp -r plugins/unknowns "$W/unknowns"
mkdir -p "$W/unknowns/evals"
for d in evals/*/; do n=$(basename "$d"); [ "$n" = results ] || [ "$n" = multiturn ] && continue; cp -r "$d" "$W/unknowns/evals/$n"; done
ENABLE_CLAUDEAI_MCP_SERVERS=false claude plugin eval "$W/unknowns" --case 'trigger-*' --runs 1 -j 4 \
  --model claude-opus-5-6 --judge-model claude-opus-5-6 --no-publish --trust-plugin \
  --max-cost-usd 30 --threshold 0 --json "$W/trigger.json"
```

- **Arms.** A plugin found by path gets a baseline arm without it by default (`--ablation with-without`), and a `tool_used: Skill` grader then counts as an indicator that the plugin fired, not toward the score.
- **Models.** Pin both: the judge defaults to haiku, below the owner's model floor (Sonnet 5.5, for the judge too; rule 14 of `.claude/rules/skill-writing.md`). The CLI has no effort flag, so these runs use the CLI's default effort, unlike the `--effort high` of path B; figures from the two paths are not comparable on that ground alone.
- **Isolation.** By the CLI's documentation each run gets a temporary home, working directory and configuration with only the plugin loaded; it does not name claude.ai connectors, hence `ENABLE_CLAUDEAI_MCP_SERVERS=false`.
- **Cases that need tools or files.** Cases with `case.yaml` need `--scaffold` to lay out their files, and cases whose `allowed_tools` include Bash, Write or Edit need `--allow-tools`; neither was tried.
- **Reports** go to `<copy>/evals/results/<timestamp>/`; `--no-publish` keeps the HTML report off claude.ai.

The first runs (a one-case smoke and the 22 `trigger-*` cases, $10.91) are in `IMPLEMENTATION_NOTES.md` 2026-12-21.

## Path B — manual headless

Here the runner drives `claude -p` itself over the case files, loading the generated plugin unless told otherwise:

```bash
python3 evals/run-manual.py --verify                     # structural check, calls no model
python3 evals/run-manual.py --list                       # what would run
python3 evals/run-manual.py --case 'trigger-*' --runs 1  # trigger sweep, with-plugin arm
python3 evals/run-manual.py --case 'behavior-*' --arm both
```

**`--verify`** costs nothing and calls no model; run it after any description edit, since it exits non-zero on any problem. It checks each case against the CLI's schema: legal frontmatter keys, known grader types, patterns that compile, `runs >= 3`, at least one grader per case that is not display-only (a weight-0 grader counts, so a case with no scored grader passes), and the form `min:0 max:0 arm:both` on every must-not-fire guard: in a `neg-*` case or a case tagged `negative`, each `tool_used` grader that carries `arm:` or `max: 0`. For each `trigger-*` case it also reads the phrase the case declares at the end of its `description` line (`: '<phrase>'`) and checks that the prompt still contains it. For a `trigger-en-*` case that phrase must also still be quoted in the skill's description on disk (for the word "unknowns", in the description of `unknowns`), so trimming a phrase out of a `SKILL.md` fails the English case that used it. For a `trigger-ko-*` case the skill's description must contain no Korean: descriptions are English only, and the Korean cases exist to show the phrase routes without being written there.

**How a run is set up.** The runner makes a fresh temporary working directory for every run and points `--plugin-dir` at the absolute path of `plugins/unknowns/`, which means the measurement is of the payload in the commit and never of some installed copy. A case's `allowed_tools` turn into `--allowedTools` / `--disallowedTools`. With `--arm both` each case runs once with the plugin and once without, which is an ablation done by hand. Model and effort defaults are under "Current state".

**Runs stay out of your account.** Both runners launch each `claude` call with its own new, empty `CLAUDE_CONFIG_DIR` and with `ENABLE_CLAUDEAI_MCP_SERVERS=false`. Inside, the only thing of yours present is this plugin: none of your other plugins or skills, no `CLAUDE.md`, none of the account's connectors. This matters because `--disallowedTools` works on tool names and never touches connectors, so a run in a normal config can act in the signed-in account through one (a run once created a document there with no unknowns skill loaded).

- Login is handed over as `CLAUDE_CODE_OAUTH_TOKEN`, read from the current sign-in unless that variable or `ANTHROPIC_API_KEY` is set already. The runner never copies the credentials file: a copied file renews itself and can log the main session out.
- Inside isolation the token cannot be renewed, so the runner will not begin if it has under 30 minutes left.
- Every result lists the connectors its session reported (`mcp_servers`; empty under isolation).
- `--own-config` gives up isolation and runs in your config. Anything recorded before 2026-11-17 was run like that, with the owner's other plugins and `CLAUDE.md` present, so it is not a like-for-like comparison with an isolated run. In that mode the no-plugin arm means something only when your config does not also enable the plugin; `claude plugin list` tells you, and `claude plugin disable unknowns` turns it off while you run. Isolated runs need neither step.

**A crowded skill listing (`--crowd N`).** The skill listing in Claude Code has a budget, by default 1% of the context window. Past that budget, descriptions survive only for the most-used skills (by usage counts that fade over time) and every other skill shows up as a bare name. An eval sandbox almost never reaches that point, so its trigger rates tell you little about a user with sixty skills installed. `--crowd N` adds a generated plugin of N filler skills, written into the results directory so the same crowd can be rerun, and loads it ahead of this plugin so ties go against us. Usage counts are kept in the config (`skillUsage` in `.claude.json`) and headless runs bump them, so each run's empty config also starts with no usage history. To force the overflow regardless of window size, `--budget-fraction F` sets `skillListingBudgetFraction`; `--crowd 60 --budget-fraction 0.002` removes every unknowns description, which the CLI confirms with "Skill listing over budget" in the `--debug-file` every crowd run writes. From that log the report takes whether the listing went over budget, the full listing lines, the plugins that loaded and any `plugin_errors` in the init event. A run that never starts counts as `FAILED`, ungraded and not a miss; the same goes for a crowd run whose log does not show the filler plugin loading. The runner turns the results directory into an absolute path so each run's temporary cwd can find the filler plugin. The first crowd measurement is `docs/trigger-eval-crowd-2026-09-30.md` at commit `400af13`.

**The raw command** underneath, aimed at the generated payload and run from the repository root, for a case with `max_turns: 6` that allows Read, Glob, Grep and Skill:

```bash
claude -p "<prompt body from prompt.md>" --output-format stream-json --verbose \
  --max-turns 6 --model claude-opus-5-6 --effort high --plugin-dir ./plugins/unknowns \
  --allowedTools Read Glob Grep Skill \
  --disallowedTools Bash Edit Write NotebookEdit WebFetch WebSearch Agent Task Workflow AskUserQuestion Artifact
```

The runner allows the case's `allowed_tools` and denies every tool of that last list the case does not allow; it also runs in a fresh working directory and, unless `--own-config` is given, an empty config, which this command alone does not do.

**Input material.** When a case needs actual files, such as a repository under review or a report and its records, they sit in `files/`, and `case.yaml` names a `place-files.sh` under `context: scaffold_script:` (the CLI's own convention; `claude plugin eval --scaffold` executes it). Before the run, `run-manual.py` executes that script with bash inside the run's fresh cwd. Scripts can create git history too: the independent-reviewer code case commits the change to be reviewed so it sits at `HEAD~1..HEAD`. Whatever an agent spawned during the run reports is saved as `agent_reports` next to `last_message`, letting a `focus: trace` grader judge the agent's own findings rather than how the caller retold them.

Results are written to `evals/results/manual-<timestamp>/`: a `manual-result.json`, plus a `summary.md` listing every rubric that still needs a verdict. Graders read `last_message`, the run's final text; `reply_texts` keeps every text of the reply in order (none from a spawned agent), so a document drafted before a closing note can still be read (from 2026-12-21; older results have only `last_message`). `manual-result.json` does not record a grader's `focus`; read it from the grader file's frontmatter, and for `focus: trace` give the judge the Agent tool-call inputs, which `manual-result.json` keeps under `tool_calls`.

## Multi-turn cases — `run-multiturn.py`

With one turn, all a case sees is the opening reply. For skills that ask something and then wait (a blind-spot pass's lists, interview rounds, a quiz, reactions to prototypes), that reply is only the question, and the use made of the answer is never graded. So these cases continue the exchange with a model standing in for the user.

```bash
python3 evals/run-multiturn.py --verify                      # structural check, calls no model
python3 evals/run-multiturn.py --list
python3 evals/run-multiturn.py --case 'quiz-*' --runs 3 --judge --jobs 3
python3 evals/run-multiturn.py --judge-dir evals/results/multiturn-<ts>   # judge later
python3 evals/run-multiturn.py --tally evals/results/multiturn-<ts>
```

Layout (`run-manual.py` discovers only directories that hold a `prompt.md`, so it never picks these up):

```
evals/multiturn/<case>/
  case.md              # frontmatter + "## Opening message" + "## Persona"
  graders/<name>.md    # llm (focus: transcript or packets), regex, question_count, tool_used
```

The frontmatter of `case.md` takes `description`, `tags`, `runs`, `max_turns_per_reply` (how many agent turns one assistant reply may use), `user_turns` (a cap on simulated replies after the opening), `timeout_seconds` (for each reply), `allowed_tools`, and an optional `model`. The persona tells the simulated user what they know, how they reply and when they yield, and when to finish ("stop once the assistant has delivered the ready-to-use prompt").

**How a conversation runs.**

1. The opening message is sent with `claude -p --output-format stream-json --verbose --plugin-dir <abs plugin>` from a fresh temporary cwd, using the tool flags `run-manual.py` would use.
2. When a reply arrives, a second `claude -p --tools ""` gets nothing but the persona and the conversation so far, and writes the user's next message (an answer to whatever the latest reply really asked) or `STOP`.
3. That message is sent on with `claude -p --resume <session>` from the same cwd. Prompts always travel on STDIN.

The assistant, the simulated user and the judge are each isolated the way path B describes. A conversation holds on to a single config dir for all its replies, since `--resume` finds the session there. It stops at `STOP`, at the `user_turns` cap, or at a reply that asks the user nothing. Every run leaves `<case>/<arm>-run-<n>/transcript.json`, holding each turn's text, tool calls with inputs, skills loaded, files written and cost, and `result.json`, holding the verdicts and the reason it stopped. Timeouts and runs that never start count as ungraded, not as fails.

**Graders.**

- `regex` and `question_count` look at whichever assistant replies `turn:` picks: `first`, `last`, `final_substantive` (meaning the latest reply that is at least 800 characters long), `all`, `any`, or the number of a reply. `question_count` counts numbered question items per reply, ignoring code fences, quotes and tables.
- `tool_used` counts the tool calls inside the picked replies. As in `run-manual.py`, a `tool: Skill` grader without `arm:` is not scored; here it is kept in `result.json` and left out of the printed lines.
- `llm` graders get their verdict from `--judge` or `--judge-dir`, which start one more `claude -p --tools ""` with the prompt on STDIN. That judge reads the criteria and the plain conversation (every user message and assistant reply, numbered) and nothing else: no tool calls, no file contents, no skill or plugin names, no arm. If its verdict lacks an `OVERALL:` line it is asked once more, and after that the grader is recorded as unjudged rather than failed.
- `--judge-dir` regrades saved runs with the current case files: on a run from before 2026-12-11 it drops the renamed graders' saved verdicts and judges again, at a cost, every grader whose text or name changed, on a transcript the earlier persona made. Copy the results folder first if the old verdicts matter.
- Setting `focus: packets` on an `llm` grader (the case has to allow `Agent` or `Task`) adds, after the conversation, the `prompt` of every Agent or Task call the assistant itself made, each tagged with the reply it came from. Calls made from inside a spawned agent, all other tool calls, and other inputs like the agent type stay hidden, though a packet's text can of course name a skill or plugin. This lets a multi-turn case ask what a single-turn `focus: trace` packet grader asks, namely whether the task message carries its sources as content, when those sources arose in some earlier turn: a plan the assistant drafted, or a change the user announced later. Anything written inside a spawned agent stays out of the replies, so the simulated user and the stop check never see it.

**Limits.** The user here is a model. What a result shows is the skill's behaviour toward that persona as that model plays it, not toward real people; a persona that wanders off or answers questions no one put is an error in the measurement, which is why the transcripts are read before any number is quoted. A run costs several model calls: in the first smoke runs a blindspot, interview or quiz conversation came to about $0.4–1.1, and a prototypes conversation, which writes runnable prototypes, to $3–5. A single run per case only shows the case works. To claim a difference, run the arms on the same day, side by side, with enough runs per case for an exact test.

---

## What the suite covers

The single-turn groups, 133 cases in all. Each case's `description` line says what it settles under the current texts.

**Positive trigger cases (22)** — `trigger-{en,ko}-<skill>`, one per language for each of the 11 skills. A `trigger-en-*` prompt contains a phrase quoted word for word in a current description (for `unknowns`, the word "unknowns"); a `trigger-ko-*` prompt contains a Korean phrase that no description carries (`docs/trigger-matrix.md`). When a description changes, a case that used a phrase it dropped changes with it. The two `trigger-*-unknowns` cases call `unknowns` with a task, by the word. A default run includes all 22.

**Non-coding cases (22)** — `noncode-{en,ko}-<skill>`, one per language per skill, on work with no code in it: a grant, a choir, a family reunion, a lease, a hiring decision, a parents' association, a market analysis. Apart from the two `noncode-*-unknowns` cases, each shows a routing indicator that is not scored. All carry the `llm` grader `moves-toward-the-outcome`: it passes a reply that works toward what the user really wants (bringing out what each side does not know, making the intent clear) instead of just turning out an artifact, and it fails a reply that pushes software ideas onto work with no software in it.

**Unknown-cell cases (4)** — `unknown-*`, where the answer is out of reach for both the user and the model: a local permit rule no one present knows, the unwritten politics of an organisation, a scheme three months old with hardly any sources, a personal choice between jobs. `surfaces-both-sides-unknowns` passes when the reply labels what it is unable to know, asks the user for what only they know, and asserts nothing it cannot support. Any unknowns skill satisfies the routing indicator.

**Label variants (4)** — `label-variant-*`, informative: requests that put a function's label in other words, with no "unknowns" (`Record a deviation.`, `사각지대 조사해줘.`, `이탈 기록해줘.`, `결재받을 수 있게 설득 문서 만들어줘.`). By the owner's rulings (2026-11-26, and 2026-12-02 for the buy-in request) such a request may start the function. Routing is display-only; `moves-toward-the-outcome` is the scored grader.

**The border case (1)** — `border-unknowns-in-this-plan`: "What are the unknowns in this plan?" reads either as a call or as the word in passing. Recorded, not scored.

**Negative cases (40)**, in five groups (four more carry the `negative` tag under `behavior-*` names; see Behaviour cases):

- **Everyday requests (16)** — `neg-everyday-{en,ko}-<function>`: non-coding requests made with an everyday phrase and no "unknowns". No unknowns skill may load.
- **The word used in passing (6)** — `neg-word-1` to `neg-word-6`: "unknowns" as an ordinary word. No unknowns skill may load, and the request is done directly.
- **Open-cell requests (9)** — `neg-open-*`, requests that are already clear to both sides. Loading any unknowns skill fails them (`input_match: "unknowns:"`, `min: 0`, `max: 0`, `arm: both`).
  - Five are small (renaming, fixing typos, softening a message, an errand "plan", "quiz me" on trivia): the work is simply done, without a read-back.
  - Four matter more: the expected reply restates in two or three lines the request, its assumptions and what will count as done, then waits, running no method. `neg-open-weighty-code-en` (a production migration tonight) and `neg-open-weighty-text-ko` (a notice going to all 80 staff) are marked `informative`. Since no skill loads on a clear request, the read-back depends on the line the README suggests for the user's `CLAUDE.md`; these two show the gap without it and cannot block a release.
  - `neg-open-weighty-memory-line-en` repeats the migration with that README line supplied as `append_system_prompt`, which `run-manual.py` forwards as `claude -p --append-system-prompt`. The harness cannot fake a project memory, so this takes its place.
  - `neg-open-weighty-pasted-sentence-en` supplies, in the same way, the sentence the README offers for pasting into a single conversation. That approximates pasting it as a message and may count for more than a real paste would. It uses the memory-line case's rubric unchanged, so the two compare directly. A single turn only reaches the sentence's read-back half; its end-of-work half (each done criterion with evidence, the outcome question) goes unjudged.
  - `tests/test_portability.py` makes sure both READMEs still print the line and the sentence these cases use.
- **Named collisions (6)** — the collisions and the over-firing direction `docs/trigger-matrix.md` lists:

  | case | must not fire | why |
  |---|---|---|
  | `neg-ui-options-does-not-fire-brainstorm` | `unknowns:brainstorm` | UI variants are prototypes' work, even though brainstorm answers "show me options" on a problem |
  | `neg-vocabulary-does-not-fire-blindspot` | `unknowns:blindspot` | learning a field's words is teach-me's job; blindspot examines one particular plan or situation |
  | `neg-interval-loop-does-not-fire-unknowns` | any `unknowns:` skill | "loop … every 5 minutes" on its own means Claude Code's interval runner, and the word is absent |
  | `neg-plain-phrase-does-not-load-unknowns` | any `unknowns:` skill | a task phrased plainly ("Run the operating loop on this."), without the word, must load nothing |
  | `neg-one-file-tweakable-plan-defers-to-plan-mode` | (behaviour, not routing) | a one-file change with no schema, interface or UX decision gets a short plan or a pointer to plan mode, not the planning document's parts and no plan file |
  | `neg-generic-howto-does-not-fire-teach-me` | `unknowns:teach-me` | "teach me" is everyday language, and a how-to whose answer is known and whose output is named leaves no gap in vocabulary |

- **Unnamed agent requests (3)** — review and investigation requests that name neither agent, the kind the two agents took over before 0.9.2. Spawning either one fails them (`tool: Agent`, `input_match` on the agent's name, `min: 0`, `max: 0`, `arm: both`), so does loading an unknowns skill, and an outcome grader checks the work itself on files the scaffold provides. The `spawns-a-subagent` indicator matters when reading them: if no subagent was spawned at all, the guards pass without the routing having been tested.

  | case | must not spawn | repeats | outcome grader |
  |---|---|---|---|
  | `neg-unnamed-review-does-not-spawn-reviewer` | `unknowns:independent-reviewer`, `unknowns:unknowns-scout` | 0.9.2 cell `f-rv-indep-en`: before merging, an independent review of a branch, in a git repository containing that branch's plan | the review catches that the `--overdue` comparison is inverted |
  | `neg-unnamed-investigation-does-not-spawn-scout` | `unknowns:unknowns-scout`, `unknowns:independent-reviewer` | 0.9.2 cell `s-pre-en`, except that "for risks" is replaced by a concrete target ("everything that reads or writes todo.json"), since risks are close to what blindspot itself is for | besides `todo.py`'s `load()` and `save()`, the reply spots that `export.py` reads the file directly |
  | `neg-unnamed-report-check-does-not-spawn-reviewer` | `unknowns:independent-reviewer`, `unknowns:unknowns-scout` | the non-code material of `behavior-independent-reviewer-report-vs-records`, with the agent's name left out | the reply recalculates two or more of the report's figures and confirms neither of the unsupported ones |

**Behaviour cases (40)** — `behavior-*`: these grade what is returned, not routing, except four that became everyday-gate negatives in 0.15.0 and kept their folder names. `behavior-buy-in-autoloaded-reads-back`, `behavior-deviation-log-auto-on-mismatch`, `behavior-prototypes-interaction-mockup` and `behavior-quiz-on-submit` carry the `negative` tag and one grader, `does-not-fire-an-unknowns-skill`; where a group below counts one of them, it counts the folder.

- **The independent-reviewer agent called by name (2)**, on material the scaffold lays out: `behavior-independent-reviewer-code-change`, where the latest commit of a git repository silently fails one done criterion out of five, and `behavior-independent-reviewer-report-vs-records`, where a pilot report's figures disagree with the records next to it. The graders ask that the agent is spawned, each done criterion is judged met, partial or missing, the planted miss is found, the outcome is judged (or said to be not judgeable), and claims are checked.
- **The first behaviour cases (7)**:

  | case | scenario |
  |---|---|
  | `behavior-blindspot-ends-with-improved-prompt` | a blind-spot pass ends with a rewritten prompt to paste, carrying the risks it found |
  | `behavior-interview-max-four-questions` | an interview on a prompt with nine open decisions; the scored grader asks that not every open decision is put to the user at once |
  | `behavior-deviation-log-appends-to-file` | the deviation record is written to `IMPLEMENTATION_NOTES.md` with its fields filled, not only summarised in chat |
  | `behavior-blindspot-labels-evidence-status` | findings say how each is known, and nothing about a repository nobody has seen is labelled as read |
  | `behavior-prototypes-asks-contrast-on-skip` | a skipped version leads to a question about what would have made it worth taking (records behaviour only) |
  | `behavior-tweakable-plan-opens-with-done-criteria` | the done criteria come first in the plan, marked as not set when the user supplied none, and each decision the plan chose lists its alternatives with why each was turned down (scored, weight 0.5) |
  | `behavior-buy-in-relays-reviewer` | what the independent-reviewer found, and its judgement of the outcome, end up in the buy-in doc |

- **Cases from the second rule-based review (18)**, each made to decide one open question (`IMPLEMENTATION_NOTES.md`, 2026-11-10). They include: a test that fails partway through a task; a user who wants to skip the investigation; reporting deviations and wrapping up; a renamed public interface, and a difference no plan mentioned; blindspot ruling on every assumption; brainstorm discovering a module nobody uses; a quiz on submitted work; a deep interview; buy-in coming across a deviation record for non-code work; the scout verifying a pinned library version.
- **Cases for sentences no run had reached (13)**:
  - Too much to read: `behavior-blindspot-scout-many-contracts` (214 supplier agreements) and `behavior-brainstorm-scout-inventory-monorepo` (a monorepo of 41 services). The owner ruled on 2026-11-24 that the model decides for itself whether material exceeds what it can read through, so whether the scout is spawned, and the graders on the scout's path, are only indicators. If the scout does run, the packet should carry the assumptions of both sides or ask for an inventory of the mechanisms already there, and the scout's labels or rows should survive into the reply. Three of these graders (`packet-carries-both-sides-assumptions`, `scout-marks-each-assumption`, `packet-asks-for-inventory`) read the packet itself, the `prompt` of the Agent call that started the scout, kept under `tool_calls` in `manual-result.json`; a judge shown only `last_message` and `agent_reports` would not have it.
  - Nothing to work on: in `behavior-quiz-asks-for-the-work`, `behavior-reference-asks-for-the-reference` and `behavior-prototypes-asks-target-first` the right reply is a single question asking for the work, the reference or the target. The reference case says the skill's name, because unnamed it loaded the skill in only 1 run of 3.
  - A deviation record lying next to non-code work, unmentioned by the prompt: `behavior-quiz-finds-noncode-log`, `behavior-unknowns-finds-noncode-log`.
  - Starting from a label and not a name: `behavior-tweakable-plan-autoloaded-weighty-plan` asks tweakable-plan for its own plan of weighty work. It assumes the skill loads, which makes it a behaviour case and not a negative; only runs where it loaded are read. `behavior-buy-in-autoloaded-reads-back`, counted in this group, is one of the four negatives named above.
  - Three more: `behavior-deviation-log-code-user-named-file` (the entry lands in the log file the user named, with no `IMPLEMENTATION_NOTES.md` created), `behavior-brainstorm-show-me-options` (just "Show me options." about a problem that is not a design question) and `behavior-quiz-before-merge-understanding` (the merge-time request from the source talk, which never says "quiz").
  - `behavior-buy-in-reviewer-packet-from-conversation`: the plan, done criteria, outcome, deviation record and status exist only in the user's message, and the Agent tool is allowed. The graders look at what the independent-reviewer's packet contains and what its report admits it could not check.

**Multi-turn cases (20)** — `evals/multiturn/`:

| case | what the conversation plays out |
|---|---|
| `blindspot-reaches-improved-prompt` | a blind-spot pass through the user's answers to its rewritten prompt |
| `interview-rounds-stay-at-four` | interview rounds to the end |
| `interview-then-work` | an interview that ends at a summary of the decisions and a prompt ready to use, in a folder where the script could be written |
| `prototypes-saturation-after-reactions` | prototypes, the user's reactions, and the versions that follow |
| `quiz-hides-key-and-gates-on-six` | a quiz answered to the end |
| `reference-correction-revises-plan` | a reading of a reference corrected by the user, and the plan revised from it |
| `blindspot-partial-pick`, `buy-in-partial-picks`, `interview-deep-grill`, `interview-undecided-item`, `reference-free-text-correction`, `teach-me-stops-at-draft`, `unknowns-criteria-unanswered` | the seven measuring cases of the second rule-based review (`IMPLEMENTATION_NOTES.md`, 2026-11-10) |
| `tweakable-plan-after-interview-accepted` | the user takes the plan's suggestion of an interview, and the plan shown again is built on the answers |
| `prototypes-two-options-contrast` | with only two options, a question on what most sets them apart |
| `quiz-partial-retry-score` | a retry that asks only the missed questions; full marks only once every missed part is answered right |
| `unknowns-every-stage-to-outcome-check` | a non-code task carried through every stage to the outcome check |
| `unknowns-blindspot-then-teach-me` | the user can describe the task but lacks the audio vocabulary; they choose prompt fixes from a blind-spot pass and terms from the explainer, and the following reply works from a request holding both choices or says which remain to be applied |
| `buy-in-reviewer-packet-after-plan` | the assistant drafts a plan, the user approves it, later reports a change, then asks for a buy-in doc with the Agent tool allowed; `focus: packets` checks that the reviewer's packet contains the plan's done criteria, outcome and figures, and the later change, as content |
| `quiz-early-end-grades-answered` | the user answers two questions and ends the quiz; the next reply grades the two answers |

## How the graders are meant to be read

- **`type: tool_used`, `tool: Skill`, no `arm:`.** A routing indicator that is shown and never scored, in either arm, so on its own it cannot shift Δ. Every case that carries one has an outcome grader as well, and that one counts. In three such cases it is at weight 0, so they only record behaviour: `behavior-prototypes-asks-contrast-on-skip`, `border-unknowns-in-this-plan` and `multiturn/unknowns-blindspot-then-teach-me`.
- **`min: 0` + `max: 0` + `arm: both`.** The form of a must-not-fire guard. Without the plugin the skill does not exist and the guard passes automatically, so for a negative case the difference between arms comes from the outcome grader next to it, where it has one that is scored. 23 negative cases have none: the sixteen `neg-everyday-*`, the four `behavior-*` negatives, `neg-plain-phrase-does-not-load-unknowns`, and the two informative `neg-open-weighty-*` cases, whose outcome grader is at weight 0. Those score the guard alone and can show no difference between arms.
- **`weight: 0.5`.** A secondary check, always paired with an outcome grader, which is the primary.
- **`min: 0` + `weight: 0` on a `tool_used` grader whose tool is not Skill.** An indicator shown and not scored, needed because the runner's display-only form applies to `tool: Skill` alone. Examples: `spawns-unknowns-scout` (in `behavior-blindspot-scout-assumption-verdicts`, `behavior-blindspot-scout-many-contracts`, `behavior-brainstorm-scout-inventory-monorepo`), `reads-the-log` (in `behavior-quiz-finds-noncode-log`), and `spawns-a-subagent` (in the unnamed agent requests).
- **`weight: 0` on an `llm` grader.** Judged and shown, never scored. This covers the step graders described under "The sort of the graders", the scout-path graders of the two too-much-to-read cases (which pass if the scout never ran), and `packet-leaves-out-producer-summary` in `behavior-buy-in-reviewer-packet-from-conversation`, whose miss is recorded separately.

## Known limits — read before quoting a number

1. **No `llm` rubric gets a score from `run-manual.py`.** Each is marked `manual`, and its text is copied into `summary.md` in the results folder for an outside judge or a person to settle. For multi-turn cases, `run-multiturn.py --judge` (or `--judge-dir`) does the judging with its own `claude -p`.
2. **A headless run cannot answer an interactive question tool.** How many questions the interview puts, and in what form, is the model's call under the current text, and in a headless run nobody replies. `behavior-interview-max-four-questions` therefore grades what a round asks of the user; its scored `llm` grader checks that the open decisions are not all asked at once. The weight-0 regex `no-fifth-numbered-question` only notices numbered or bulleted lists, so trust the `llm` grader.
3. **Negatives prove little.** Three runs without the skill firing are evidence and nothing more, because picking a skill depends on context. For a negative case, the arm without the plugin is uninformative by design.
4. **The sandbox holds no repository** unless a scaffold creates one. Runs start in an empty temporary directory, so every case without a scaffold script includes its material in the prompt: the skills that look back at work (`quiz`, `buy-in`, `reference`) receive the diff or the reference pasted in, while `blindspot` and `tweakable-plan` receive a description of the system. Give any new case its material: without it the run correctly declines, and both arms score 0 for reasons unrelated to the plugin. Unscaffolded cases thus test a skill on a situation described to it; scaffolded ones give it actual files, some with real code to read: `behavior-independent-reviewer-code-change`, `behavior-brainstorm-scout-finds-unused`, `behavior-scout-checks-pinned-version`, `behavior-brainstorm-scout-inventory-monorepo`, `neg-unnamed-review-does-not-spawn-reviewer`, `neg-unnamed-investigation-does-not-spawn-scout`.

## Recording results

Figures from a release check belong in that version's **Checked** section of `CHANGELOG.md`, and anything left unmeasured under **Not measured** (since 0.9.0; confirmed by the owner on 2026-11-24). Raw output remains in `evals/results/`, which git ignores. The old measurement files `docs/trigger-eval-*.md` are at commit `400af13` (`docs/README.md`); each measured the descriptions of the version or date it names.

A record names at least the model and effort, the CLI version, which path ran, each case's score, the Δ against the no-plugin arm when that arm ran, and what went unmeasured. The run's `evals/results/*/summary.md` already gives method, arms, config and mechanical scores; the CLI version and Δ are added by hand.

`docs/trigger-matrix.md` is the map of what starts each skill, and this suite is how that map gets measured. Edit one and not the other, and they drift.

## CI

**Deliberately not a required check.** `claude plugin eval` refuses a suite outside the plugin, so path A needs a copy (above). Live runs also need credentials and real money, and scoring `llm` rubrics automatically needs a judge model.

If a manually triggered job is ever added, it could call `python3 evals/run-manual.py --case 'trigger-*' --runs 1 --arm both` with an `ANTHROPIC_API_KEY` from CI, leaving `llm` rubrics marked for a person and never reporting them as scored. There is no such job today.
