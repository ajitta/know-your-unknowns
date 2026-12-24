---
paths:
  - "skills/**/*.md"
  - "claude-code/agents/**/*.md"
---

# Writing skill and agent text

The first reader of a skill or agent text is a model; maintainers come second. The target is claude-opus-5-6 at effort high.

Anthropic's [Skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices) sets the standard. If one of these rules contradicts that page, the page wins and the rule here is rewritten (owner's ruling, 2026-12-08). The exceptions are the model a judging run uses, which the owner ruled, and the practices this repository does not adopt; `docs/skill-authoring-guide.md` gives both, under "Supported models and effort" and "Practices not adopted". Adding a practice to that second list needs the owner's word. For a practice-by-practice comparison of the page with this repository, see `docs/skill-authoring-guide.md`.

How the rules divide:

| Rules | Decide |
|---|---|
| 0 | What the plugin is for |
| 1 to 6 | What a text is |
| 7 to 12 | How a text reads |
| 13 to 16 | How a change to a text is judged |
| 17 | What every sentence of a text is for, and what stays out |
| 18 | What a description holds |

A passage that reads badly is restructured. Trimming it by deleting words that carry a condition does not count as a fix.

Rule numbers are permanent, and so is each rule's subject. Older wording lives in this file's git history.

## Purpose

0. **The plugin serves three of the four cells of what the user and the AI know about a task, in any domain.** The four cells adapt the Johari window: the user stands where "self" stood, the AI where "others" stood, and the knowledge in question concerns the task at hand rather than either person. Pane names belong to developer documents. In shipped text (skills, agents, descriptions, the plugin README) each cell is described in ordinary words, and README.md and README.ko.md each use the pane names exactly once, when crediting the source.

   | Cell (user : AI) | Pane | Plain words in shipped text | What happens without the plugin | What the functions do | Functions |
   |---|---|---|---|---|---|
   | known : known | **Open** | what both of you know | Nothing is missing on either side; the AI just does the request, and does it well. | Nothing; this cell is outside the plugin. Called on such a request, a function simply does it (rule 5). | — |
   | unknown : known | **Blind** | what the user does not know and you do | The work may be right, yet the user, or someone who must approve it, has no way to tell. | Surface what the user or the approvers are missing. | teach-me, quiz, buy-in |
   | known : unknown | **Hidden** | what you do not know and the user does | The user corrects the AI round after round before the result lands. | Before deciding, ask about or read back whatever the AI lacks or cannot weigh. | interview, reference |
   | unknown : unknown | **Unknown** | what neither the user nor you know yet | Something gets produced, but it probably misses the outcome. This cell is the largest. | Surface what both sides are missing, the AI's gaps as well as the user's. | blindspot, brainstorm, prototypes, deviation-log, tweakable-plan |

   `unknowns` works across all three cells. It holds the grounds for choosing which gap deserves attention and how deep to go, and it hands the work to the function meant for that gap.

   **Output** names the thing the AI produces; **outcome** names what the user is really trying to achieve. Because a result can satisfy every done criterion and still fall short of the outcome, the closing check, done with the user, is whether the outcome was reached.

   This rule governs every choice made about a text. Grounds, examples, labels and returns have to hold in any field (research, policy, events, hiring, personal decisions, code); code appears as one case among several.

   Reason: work with an AI breaks down where one party is missing what the other has, or where both are missing it. In the open cell there is nothing to fix, and method text read there just crowds the request. Keep two situations apart. When the user calls `unknowns` with a task, that text lays out the outcome, the done criteria and the limits so the user can correct them before the work starts. When the user calls nothing, no text is loaded at all; for a weighty request that both sides already understand, the brief read-back is the line the README suggests for the user's own instructions (its Scenario A), not part of any skill (owner ruling 2026-11-28).

## What a text is

1. **A text has four parts: what it is for, what it works from, the steps, and what it returns, with the grounds for judgment beside the steps.**

   | Part | In a function | In an agent |
   |---|---|---|
   | Its purpose, stated as the condition that is true once it is finished, and why that condition matters; after that, the no-gap paragraph (rule 5) | The opening paragraphs | The opening paragraphs, with no no-gap paragraph |
   | The inputs | `## What it works from` | `## What you work from` |
   | Where the order of the work matters | `## Steps` | `## Steps` |
   | What the model needs to know to pick its own approach | `## What bears on your judgment` | `## What bears on your judgment` |
   | What is handed back, and the conditions on it | `## What it returns` | `## What you return` |

   A text may add a section for each thing that several steps draw on: the hand-off to an agent (`## Using the scout`, `## The check`), or the reviewer's `## Checking a claim by its type`. `unknowns` has no `## Steps` or `## What it returns`; its own sections stand in their place: `## How it is called`, `## Running one function after another`, `## Steps for a task carried through`, `## Labels`, `## Agents` and `## The ten functions`.

   Reason: the page asks for three things: a summary of what the skill does, plain steps for work with several stages, and latitude that fits the task. These tasks call for wide latitude, since many approaches can work and the right one turns on the case. The text therefore leaves the method inside each step to the model and gives it grounds to choose by: why a technique works, what goes wrong without it, what the result has to enable. A model that knows the reason can cope with cases the author never imagined.
2. **Order that matters is written as numbered steps.** A step states the work and, where the next step waits on one, the condition that has to be met before it starts ("The user's account comes first", "Grade nothing until every question you plan to ask has been asked and has either an answer or a skip"). If the reason behind a step would change the way it is done, the step states that reason.
   - Steps mark stages; they are not scripts. The number of questions, the choice of sources, the count of versions are all left to the model, with grounds given under `## What bears on your judgment`.
   - A figure that rests on nothing stays out. Counting is the model's decision.
   - A step refers to `## What it returns` for the contents of a deliverable instead of restating them.
3. **A condition on what is returned stands at the sentence that makes the thing.** The pattern is blindspot's "The request rewritten as a prompt that carries everything above and is ready to send unchanged", never a prompt made in one sentence and constrained three paragraphs further down. Conditions that drift away from their object tend not to be met. The same applies to fallbacks, for when no agent can start, no file can be written or no user replies: state the fallback in its own sentence beside the thing it concerns ("If no agent can be started, do the reading yourself"), with no separate branch for each host.
4. **Each of the ten functions stands alone.** No function names another, and a function acts the same way whoever calls it. When some other function has already run, it speaks of what "an earlier skill returned" (tweakable-plan and interview: "an earlier skill's return") and takes that material along with its labels. Only `unknowns` decides an order among functions. Its function table has a row for every function, giving the gap that function closes, what it receives and the main part of what it returns, and any change to what a function takes in or gives back is checked against its row. Functions may name the two agents and "the unknowns skill"; the agents' descriptions, in turn, name the skills that call them.
5. **A request with no gap of the function's kind is simply done.** In each function the second paragraph says so, in that function's vocabulary: carry out the request, note in a single line that no gap of the function's kind was found, and disregard the remainder of the text. tweakable-plan works differently, by the owner's ruling of 2026-11-28: if the work contains no decision worth a review document, it hands back a short plan together with a line explaining that.

   Reason: before this sentence existed, a function called by name delivered its entire return even when the request had no gap. Altering the sentence alters behaviour (rule 14).
6. **A text adds only what the model does not already have, and its examples are concrete.**
   - Test every sentence: is it something the model needs, and does it earn the tokens it costs? Keep a ground when it changes what the model does; drop a general truth that changes nothing.
   - Examples are short and specific ("sorting a line", "the data model, the migration approach"), and where a text has several they come from different fields (rule 0).
   - If a deliverable lives in a file, the text may supply a default layout in a code block (as deviation-log does for an entry). It then says that the layout is only a default and names the part of it that must hold.
   - An example must never coincide with the request, subject or material of any case used to judge the text, since a pass would then reflect the example instead of the condition. Two examples are kept by ruling, and the cases avoid them: the chain in `unknowns` ("unknowns: a blind spot pass, then interview me on what it leaves open") and "sorting a line" in blindspot and quiz.

## How a text reads

7. **Don't hard-wrap prose.** Inside a body, a paragraph or a list item occupies one line, and wrapping is the editor's job. To make lines into separate items, put a blank line or a list marker between them; adjacent lines with neither are rendered as a single paragraph. Exceptions: fenced code blocks are laid out as they should read, and frontmatter keeps its forms — a skill's `description` is a folded scalar (`description: >`), an agent's is a literal block (`description: |`) — because the tests parse them that way.
8. **Allow only one reading.** Make clear who acts and on what. Spell out what follows when the user skips or declines ("what they skip moves on as unanswered") rather than writing something like "never block on it". Scope words ("only", "every", "on") must be exactly as narrow as meant.
9. **One name per thing, in every text.** Any new sentence uses the names below, and renaming means changing all thirteen texts in the same change.

   | Thing | Its one name |
   |---|---|
   | What the AI makes; what the user is trying to achieve | *result* in the skill and agent texts (`unknowns` has "output" once, for sheer volume), *output* in developer documents; *outcome* in both (Korean 산출물 and 성과; plain "outcome", with no qualifier) |
   | How "done" is recognised | *done criteria* |
   | What must keep working, and what may be used up or altered | *limits* |
   | A point where the work departed from its plan; the record that collects them | *deviation*; *deviation record* (the skill is `deviation-log`; no body calls the record a log, so no body speaks the skill's label) |
   | The cells | the ordinary words in rule 0's table (pane names only in developer documents and once in each README) |
   | The model; the user | "you"; "the user". Agent texts add "your reader", and the scout calls the person whose request it is the "owner", because an agent never addresses the user. |
   | The tag showing whose something is or how a fact is known | *label* (as noun and verb) |
   | Whose something is | *the user's* (they said it, or confirmed it once they saw it written down), *yours* (the model put it in; tweakable-plan writes *the plan's*, because others read that document and "yours" would not tell them whose), *undecided* (no one has decided it); and *deliberately left open*, which counts as the user's |
   | How a fact is known | *read*; *ran*; *inferred* (follows from something read or stated); *general knowledge* (how such things usually go, unchecked here); *not checked*; and *unsettled* for what no one here can settle |
   | In buy-in's document, whatever is unfinished, unknown or unverified | *open items* (never "limits", which belongs to the row above) |

   Where more than one text carries the same sentence, the copies match exactly, so that one search turns up every copy and an edit to one is an edit to all. Currently shared:
   - "Don't run this method on a request that has no such gap; the method would only get in the request's way." and, later in that paragraph, "and ignore the rest of this text."
   - "Anything an earlier skill returned in this conversation, labels included: whose each item is and how each fact is known."
   - "A finding is only as good as its basis.", between blindspot and the two agents
   - the label lines for how a fact is known, wherever a text lists them ("**Read:** you opened the source; say where." and the five that follow it). Each text lists only the labels its own work can produce: independent-reviewer uses "Inferred from what was read" because it works from sources rather than statements, and teach-me uses two labels, placing "not checked" under general knowledge for anything an outside body controls. Three lines differ where the agent's work asks more: unknowns-scout's **Read** line asks for the file, line, section or record, and its **Ran** line adds "Never label something as run unless you ran it."; independent-reviewer's **Not checked** line asks why as well as where to look.
   - "The agent sees none of this conversation. Give it", wherever a function hands work to an agent (blindspot, brainstorm, buy-in)
   - "The user sees the scout's report only through you.", in blindspot and brainstorm
   - "each named source read, or reported as not read." and "anything you drop, name and explain.", in blindspot and brainstorm
   - "**Write the report** laid out under "What you return".", in the two agents
10. **Bold marks a term the reader must find again**, or names a step, a ground or a deliverable at the start of its item. It never covers a whole sentence of running prose. Four bold phrases in one line leave no emphasis at all.
11. **Parallel items each get their own row or their own labelled bullet, and a bullet treats one thing.** If each of several items is treated in its own way, give every one a table row, or a bullet opening with its bold label. Table cells carry nothing the prose did not. Length alone is no fault, and there is no word limit: a bullet that treats two things becomes two. A bullet that is collecting several parenthesised conditions should become a short list or a table.
12. **Moving a sentence can change its meaning.**
    - Nesting it under a sub-bullet or a condition, or pulling it out from under one, changes the cases it covers.
    - Breaking a sentence in two can leave a qualifier that governed all of it governing only one half. Put the qualifier where it still governs every half.
    - A table or a list slipped in between a sentence and the words that point back at it ("these", "this") changes their target. Restate the noun.
    - After a split, *also*, *so*, *otherwise* and pronouns may point at nothing. Use the noun again.

    If it is unclear how far the original reached, leave the sentence in place, add a **Todo for human** to `IMPLEMENTATION_NOTES.md`, and ask the user.

## Judging a change

All thirteen texts have been restated whole twice, each time on the owner's word (2026-12-08 and 2026-12-09; `IMPLEMENTATION_NOTES.md` has the readings under each date, and `CHANGELOG.md` the runs made since). Every change falls under rule 14.

13. **Before editing, find text that tests and graders quote.** Search `tests/` and `evals/` for phrases from the file you are changing. No test fixes a sentence or a step of a body, but eval graders quote body sentences word for word. The tests and the packager do hold a text to these:
    - every skill description's gate, exactly, and the description's length;
    - two phrases in each agent description (`tests/test_agent_descriptions.py`);
    - buy-in naming `independent-reviewer`;
    - strings that must not appear in any shipped file (a pane name, `AskUserQuestion`, `.html`, `$ARGUMENTS`);
    - `/references/` in a body, which reflects the current fact that no skill has a reference file and not a principle (a skill that gets one updates those tests in the same change, `docs/skill-authoring-guide.md`);
    - every backticked path in a body pointing at a file that exists.

    The last two hold for skill bodies and not for agent bodies. The list gives the checks an edit most often meets and is not the whole of them: `tests/test_portability.py`, `tests/test_skill_descriptions.py`, `tests/test_trigger_containment.py`, `tests/test_renamed_skills.py`, `tests/test_agent_descriptions.py`, `tests/test_package.py` and `validate_skill` in `tools/package.py` hold the rest (a description equal to its entry in `scripts/skill-descriptions.json` and keeping the phrases the READMEs advertise, the frontmatter keys and their forms, a skill body of 500 lines at most, strings of features removed since, no Korean and no year in a shipped text).

    When an approved change deletes something a test quotes, rewrite the test around what still matters rather than keeping the sentence alive for it. Before renaming a heading or renumbering anything, also search `docs/` and `README*.md` for references to it.
14. **Which check a change needs depends on what it can alter: reading the diff, a review of its conditions, or a run.** The table settles it; if unsure, pick the row that requires a run.

    | The change | Judged by |
    |---|---|
    | Wording in a body that cannot alter behaviour (a typo, a heading nothing cites) | Read the whole of `git diff --word-diff=plain` and confirm that no condition was touched. If one was moved, split or reworded, the last row applies. |
    | Any change to a body that no other row covers, or to frontmatter other than a description | A paired run on a task for that text. A brand-new text has no earlier version to pair with, so the owner decides what runs it gets. |
    | A change to a skill's or an agent's description, however small | Its routing cases in `evals/` (trigger, non-coding, label and negative cases, plus the negatives on the bare word), one run each. A case that misses is run twice more, and missing two of three makes it a routing miss. If the case missed under the previous description too, the change did not cause it (rule 15). |
    | A whole text or a whole section restated in new sentences, on the owner's word for that restatement | A review of its conditions. Paired runs test the lines a change was aimed at, and a restatement aims at none; the owner may still order old and new text run on the skill's cases. Someone who did not write the restatement sets it against the text it replaces, condition by condition (rule 16), and reads it again after each round of fixes until a reading turns up nothing new. Every condition the review finds added, dropped or altered goes to the owner: if he says to restore it, it is restored; if he keeps the change, it is treated as a second-row change and run accordingly. A changed description brings in the third row as well. Until the text is run it counts as unrun, and the owner decides which runs a release then needs. |
    | A change to part of a body that is meant to keep behaviour (a paragraph split or reordered, a name brought to rule 9's) | A review of its conditions, by someone who did not make the change: each changed passage is set against the one it replaces, so that each removed condition shows up again and each moved or split sentence still covers what it did (rules 12 and 16). If a condition turns out added, dropped or altered, the change is mended and read again, or it is treated as a second-row change and run. A paired run cannot judge a change of this kind, since it keeps only what the earlier text fails. |

    Under any row, run the commands in `AGENTS.md` ("Commands").

    Conditions on any run:
    - **Write the verdict's terms first.** Decide, before running, what result keeps the change and what result sends it back; terms set after the result lean toward it.
    - **The task** is either a case in `evals/` for the skill or a task whose key was written ahead of the run, run with the text loaded. The release records name which.
    - **The reader did not write the change,** and reads with no explanation from the writer.
    - **A line a run is read by** says what is counted and where (its own entry only, or every place the thing recurs). When that decides the reading, the line also says what sort of thing it judges:
      - a fact about the work or the world: checked against a source;
      - a decision or a commitment: checked against who made it;
      - a taste, a wish or a reason: checked against the person's own words.

      Quoted words decide a verdict no matter who found them. If readers disagree and the line cannot resolve the reading, the result is that the line does not decide, and the line is what changes. A line rewritten after a run settles nothing until someone who has not read the run under the old line reads it under the new one.
    - **A run for a change to a body is paired:** the earlier text and the changed text, three runs apiece on the same task. The change is kept only if each line it targeted passes in all three runs of the changed text and in no more than one run of the earlier text. Every other result decides nothing, which means the change is not kept. A text is taken back only on the owner's confirmation; until he gives it, the changed text remains on the work branch, recorded as undecided. (The owner picked this design on 2026-12-08 from options the agent wrote; the 3-of-3 against at-most-1-of-3 threshold is the agent's proposal he approved, and that it applies to each targeted line, and this wording, are the agent's and were not put to him; taking back only on his confirmation is his own word. `IMPLEMENTATION_NOTES.md`, 2026-12-08 and 2026-12-11.)

      Reason: a single run of the changed text cannot distinguish a fault the change caused from one already present (rule 15), and when several lines are in play, a sound change can fail one of them by chance and be reverted on noise alone; with one run per change, no record can show whether that ever happened. If a change has no real effect and its line passes half the time, it survives about one time in sixteen; a genuine effect weaker than "almost always fails before, almost always passes after" will usually come out as no decision.
    - **The owner reads each verdict that keeps or takes back a text** against one to three of the quotes it depends on, beside the run's output, and his reading is written down in his words. A verdict to take a text back is carried out only after he confirms it. (The owner picked this on 2026-12-08 from options the agent wrote; that his reading is written in his words follows the same audit's recommendation 3, which he approved; this wording is the agent's and was not put to him. `IMPLEMENTATION_NOTES.md`, 2026-12-08 and 2026-12-11.)

      Reason: the model following the text, the simulated user, the readers and the checkers come from a single model family, so their agreement is not outside evidence.
    - **A judging run is made on the target,** claude-opus-5-6 at effort high, both for routing and for a body. The owner asked on 2026-12-25 for the skills to run best on Opus 5.6 and set the effort himself; that the request moves the target and the judging model is the agent's reading of his words (`IMPLEMENTATION_NOTES.md`, 2026-12-25). `evals/engine.json` holds the model and effort the runners default to. The record states the model and effort; verdicts recorded before that date were made on claude-opus-5-5 or claude-fable-5-2 and stand as records.
    - **No model below Sonnet 5.5** (`claude-sonnet-5-5`) runs a text, plays the user or judges a run (owner, 2026-10-09, said of a tool's model, and 2026-12-22, for the judge; that it covers the other two is the session's reading. The words are in `IMPLEMENTATION_NOTES.md`, 2026-12-22). Where a tool's own default is lower, pin the model.
    - **A run costs money and the owner's time.** It happens only with the owner's approval, after its price and duration are stated, and a run whose result could not change the decision is skipped (a third run after two misses out of two, a case that no changed text affects).
    - **A text that was not run was not tested with a model;** say so. `evals/run-manual.py --verify` and `evals/run-multiturn.py --verify` only check the eval suite's structure.
15. **A fault a run shows is changed at its cause, or left and reported.** A symptom does not get its own sentence. Find what the text lacked or got misleading and fix that one thing. If the same task shows the fault under the text from before the change, the change did not introduce it; report it and fix it only as a separate change.

    Reason: a sentence added for one failing case is read on every run and pulls attention from the rest of the text. The page says the same about iteration: observe what the model does with the skill and revise from that, not from guesses.
16. **A changed text gets one independent review;** a restated text gets the readings set out in rule 14's fourth row. The reviewer must not be the author of the change. The reviewer receives the text being replaced and the tasks it is judged on (without their keys), and reports anything that would harm the user or defeat the text's purpose, any behaviour the purpose needs that no longer happens, and, for a function, whether its inputs still accept what an earlier skill returned. If the dia-regula skill is installed, the review uses it. Each fix made for a finding is read again by that same reviewer.

## What the text is for

17. **Every sentence says what the text is for, what it works from, what is done, what is returned, or a fact the model needs to judge how.** The plugin is there to surface and resolve what is unknown in rule 0's three cells. Concretely, its texts examine how the plan differs from the ground it lands on, supply vocabulary the user lacks, lay out alternatives for the user to react to, ask about what the AI is in no position to know or weigh, set the AI's own gaps beside the user's, label what has been confirmed apart from what is assumed, keep a record of where the work departed from its plan, test whether the user can account for the result, and confirm with the user whether the result reached the outcome.

    Leave out guard prose, meaning:
    - prohibitions or stop-and-ask fences on what the model does, with no reason attached ("Never …", "Stop and ask before …"). A condition on what the return says ("Never label something as run unless you ran it.") belongs to the return and is not one of these.
    - promises to stay read-only, temporary-directory rules, lines forbidding commits or installs
    - `tools:` allow-lists in agent frontmatter, and `allowed-tools` in a skill's
    - identity lines ("You are a …")
    - git procedure (one branch per agent, commits made automatically, `isolation: worktree`)

    Of limits on what the model does, one survives if it states why it exists: "Do none of the work", "What you deliver is the check. Hand the work back untouched", each with its reason in the same sentence or the paragraph before it. Phrase it as what gets returned and what is left to whom, not as a prohibition. Agents inherit every tool; they may write code, tests and scripts, and use git.

    Reason: no sentence can enforce anything. A user who needs enforcement sets it up in their own harness (permission modes, hooks, sandboxes), which does what words cannot; meanwhile every guard sentence costs attention on each run, taken from the sentences that do the work.

## Descriptions

18. **A skill description is the short text: 200 characters or fewer, in the third person.** It gives the skill's name as the user knows it ("Blind-spot pass —", "Teach me my unknowns —"), the skill's purpose, and, as its final sentence, its gate. A description refers to the model as "the AI" and to the user as "the user", since every host that loads it inserts it into the system prompt, where the page wants third-person wording. In a gate, the quoted phrase that can start a function without the word "unknowns" is that function's *label*; five of the functions have one.

    | Skill | Gate |
    |---|---|
    | `unknowns` | `Use only when the user calls it by the word "unknowns"; the word used in passing is not a call.` |
    | a function with a label (blindspot "blind spot pass", buy-in "buy-in doc", deviation-log "deviation log", prototypes "divergent prototypes", tweakable-plan "tweakable plan") | `Use only on "<label>" or when the unknowns skill runs it.` |
    | a function without a label (brainstorm, interview, quiz, reference, teach-me) | `Use only when the unknowns skill runs it.` |

    The word "unknowns" starts `unknowns` and no other skill; a request that contains both the word and a function's activity ("unknowns, quiz me on this") is routed through `unknowns`. A function can also be started by its slash command (`/unknowns:<skill>`), which the host loads without consulting the description. Everyday phrases ("make a plan", "teach me", "quiz me") are not triggers, and no gate says "invoked by name": a gate worded that way once loaded a function on an everyday phrase that happened to contain the function's name. A description states what the skill is for rather than how it works, and says nothing about clear requests. `tests/test_portability.py` fixes every gate exactly. The skill's entry in `scripts/skill-descriptions.json`, used by the single-skill upload zips, is the same text, so the two change together. A function uploaded by itself still carries a gate that requires `unknowns` alongside it.

    Wherever this rule is stricter than the page, the stricter version stands, because the page allows it: 200 characters is well inside the page's 1,024, and a gate is the page's "when to use it", written for a skill that should load only when called.

    Reason: all descriptions load in every conversation, whether their skills run or not. Editing a description is a routing change, so rule 14's third row applies. (The limit: owner, 2026-11-12; the gates: 2026-12-02; the third person follows from the page prevailing, 2026-12-08. Routing figures: `CHANGELOG.md` 1.0.0 and 1.1.0.)

    Names and quoted labels keep their exact wording ("Teach me my unknowns", "tweakable plan").

    A request that says a label in other words may start that label's function without the word "unknowns", and that start is not a routing miss (owner, 2026-11-26 and 2026-12-02; the `label-variant-*` cases, whose routing is shown and not scored). Everyday phrases that name what a function does are still not triggers.

    An agent's description has no 200-character limit. It says what the agent does and what it should be handed, and ends by saying when to spawn it ("only when the user names this agent or an unknowns skill (…) calls for it") and where other workflows' agents take over ("use the agent that workflow names"); `tests/test_agent_descriptions.py` fixes both.
