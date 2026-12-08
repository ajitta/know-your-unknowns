---
paths:
  - "skills/**/*.md"
  - "claude-code/agents/**/*.md"
---

# Writing skill and agent text

Skill and agent text is read by the model first and by maintainers second. The texts are written for claude-fable-5-2 at effort high.

The standard is Anthropic's [Skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices). Where a rule in this file and that page disagree, the page is followed and this file is changed (owner's ruling, 2026-12-08). `docs/skill-authoring-guide.md` maps the page onto this repository practice by practice.

What each group of rules decides:

| Rules | Decide |
|---|---|
| 0 | What the plugin is for |
| 1 to 6 | What a text is |
| 7 to 12 | How a text reads |
| 13 to 16 | How a change to a text is judged |
| 17 | What stays out of a text |
| 18 | What a description holds |

Fix a hard-to-read passage by restructuring it, not by cutting words that carry a condition.

The numbers are stable: a rule keeps its number and its subject. Rule 2 changed its ruling on 2026-12-08 (steps are now written where order matters), and rules 1, 6, 9, 14 and 18 changed in part on the same day; the earlier wording is in the history of this file.

## Purpose

0. **The plugin serves three of the four cells of what the user and the AI know about a task, in any domain.** The cells are the Johari window's panes, adapted: self is the user, others is the AI, and the knowledge is about the task at hand, not about oneself. The pane names are for developer documents. Shipped text (skills, agents, descriptions, the plugin README) describes each cell in plain words, and each README names the panes once, where it credits the source.

   | Cell (user : AI) | Pane | Plain words in shipped text | What happens without the plugin | What the functions do | Functions |
   |---|---|---|---|---|---|
   | known : known | **Open** | what both of you know | The request is self-evident and the AI does it well. | Out of scope. A function called on a request with no gap of its kind does the request (rule 5). | — |
   | unknown : known | **Blind** | what the user does not know and you do | The AI may build it right, but the user (or an approver) cannot judge it. | Bring out the user's or the approvers' gaps. | teach-me, quiz, buy-in |
   | known : unknown | **Hidden** | what you do not know and the user does | The user keeps correcting the AI until the result comes out. | Ask or read back what the AI does not know or cannot judge, before deciding. | interview, reference |
   | unknown : unknown | **Unknown** | what neither the user nor you know yet | Output appears, but it is unlikely to achieve the outcome. The widest cell. | Bring out both sides' unknowns: the user's and the AI's own. | blindspot, brainstorm, prototypes, deviation-log, tweakable-plan |

   The `unknowns` skill serves all three cells. It holds the grounds for judging which gap matters and how far to go, and it runs the function made for that gap.

   **Output** is the artifact the AI produces. The **outcome** is the achievement that matches the user's ultimate intent. A result can meet every done criterion and still miss the outcome, so the last check, made with the user, is whether the result achieved the outcome.

   Every decision about a text follows this rule. Write grounds, examples, labels and returns for any domain (research, policy, events, hiring, personal decisions, code), with code as one example among several.

   Reason: an AI-assisted task goes wrong where one side does not know what the other knows, or neither knows yet. The open cell needs nothing, and every sentence of a method read there competes with the request. Two cases are kept apart. When the user calls `unknowns` with a task, its text has the outcome, the done criteria and the limits stated for them to correct before the work. When the user calls nothing, no text is loaded: for a request that is clear to both and carries weight, the short read-back lives in the line the README gives for the user's own instructions (its Scenario A) and not in a skill (owner ruling 2026-11-28).

## What a text is

1. **A text has four parts: what it is for, what it works from, the steps, and what it returns, with the grounds for judgment beside the steps.**

   | Part | In a function | In an agent |
   |---|---|---|
   | What it is for, as a state that holds when it is done, and why that matters; then the no-gap paragraph (rule 5) | The opening paragraphs | The opening paragraphs, without the no-gap paragraph |
   | The inputs | `## What it works from` | `## What you work from` |
   | The order of the work | `## Steps` | `## Steps` |
   | The facts the model needs to choose the way itself | `## What bears on your judgment` | `## What bears on your judgment` |
   | The deliverables and the conditions on them | `## What it returns` | `## What you return` |

   A text may add a section for one thing that several steps use: the hand-off to an agent (`## Using the scout`, `## The check`), the reviewer's `## Checking a claim by its type`. `unknowns` has sections of its own: `## How it is called`, `## Running one function after another`, `## Steps for a task carried through`, `## Labels`, `## Agents` and `## The ten functions`.

   Reason: the page asks for an overview that says what a skill does, clear steps for a multistep task, and freedom matched to the task. These tasks are high-freedom: many ways are valid and the right one depends on the case. So the way inside a step is left to the model, and the text gives the grounds: why the technique works, what goes wrong without it, what the result has to make possible. A model that has the reason can meet a case the writer did not foresee.
2. **Order that matters is written as numbered steps.** A step says what is done and what has to hold before the next one starts ("Get the user's account before anything else", "Grade nothing until every question you plan to ask has been asked and has either an answer or a skip"). A step carries its reason in a sentence where the reason changes how the step is done.
   - A step names a stage, not a script: how many questions, which sources, how many versions stay the model's to judge, with the grounds under `## What bears on your judgment`.
   - A number with no ground behind it is not written. A count is the model's to judge.
   - Steps do not repeat the deliverables. A step points to `## What it returns` for what a deliverable holds.

   Until 2026-12-08 this rule read "No procedure is given as instructions" and the texts held no steps. The page's guidance ("Break complex operations into clear, sequential steps"; checklist item "Workflows have clear steps") is followed instead.
3. **A condition on what is returned stands at the sentence that makes the thing.** Write "their request rewritten as a prompt that carries these", not a prompt in one sentence and its conditions three paragraphs away. A condition placed away from the thing it conditions tends not to hold. The same goes for what holds where an agent cannot be started, a file cannot be written or no user answers: the text says it in its own sentence at the thing concerned ("If no agent can be started, do the reading yourself"), with no branch per host.
4. **Each of the ten functions stands alone.** It names no other function and does the same thing wherever it is called. Where another function ran before it, it speaks of what "an earlier skill returned" and takes that with its labels. Only `unknowns` puts functions in an order. Its function table holds, for each function, the gap it closes, what it is handed and the main of what comes back, so a change to what a function works from or returns is checked against that function's row. A function may name the two agents and "the unknowns skill"; the agents' descriptions name the skills that call them.
5. **A request with no gap of the function's kind is simply done.** Each function's second paragraph says so in that function's terms: just do the request, say in one line that nothing of the function's kind was found, and ignore the rest of the text. tweakable-plan differs, by the owner's ruling of 2026-11-28: where the work holds no decision worth a review document, it returns a short plan with a line saying so.

   Reason: without the sentence, a function called by name ran its whole return on a self-evident request. It was run on such a request for interview and brainstorm only. A change to it is a change to behaviour (rule 14).
6. **A text adds only what the model does not already have, and its examples are concrete.**
   - Ask of each sentence: does the model need this, and does it justify its tokens? A ground stays when it changes what the model does. A general truth that changes nothing is cut.
   - An example is a short, concrete case in parentheses ("a line to sort", "the data model, the migration approach"), from more than one domain where there are several (rule 0).
   - A deliverable kept in a file may have a default layout in a code block (the deviation-log entry). The text says that the layout is a default and which part of it has to hold.
   - An example in a text is not the request, the subject or the material of a case the text is judged on: a pass would then show the example and not the condition. Two examples stand by ruling and are worked around in the cases instead: the chain in `unknowns` ("unknowns: a blind spot pass, then interview me on what it leaves open") and "a line to sort" in blindspot and quiz.

## How a text reads

7. **Don't hard-wrap prose.** One line per paragraph or list item in a body; let the editor wrap it. Lines meant as separate items need a blank line or a list marker between them: consecutive lines with neither render as one paragraph. Two exceptions: a fenced code block is laid out as it should be read, and frontmatter keeps its forms, since a skill's `description` is a folded scalar (`description: >`) and an agent's is a literal block (`description: |`), and the tests read them in those forms.
8. **Allow only one reading.** Say who does a thing and to what. Spell out what happens when the user skips or declines ("what they pass over goes on as unanswered"), not a phrase like "never block on it". A scope word ("only", "every", "on") is as narrow as it is meant.
9. **One name per thing, in every text.** A new sentence uses these names, and a rename is made in all thirteen texts at once.

   | Thing | Its one name |
   |---|---|
   | The artifact the AI produces; the achievement the user is after | *output*; *outcome* (Korean 산출물 and 성과; plain "outcome", with no qualifier) |
   | What "done" looks like | *done criteria* |
   | What has to stay working, what may be spent or changed | *limits* |
   | A place where the work left its plan; the record of those places | *deviation*; *deviation record* (the skill is `deviation-log`; the record is not called a log in a body, so that no body says the skill's label) |
   | The cells | the plain words of rule 0's table (the pane names only in developer documents and once per README) |
   | The model; the user | "you"; "the user". An agent's text also has "your reader" and "the request's owner", since an agent does not speak to the user. |
   | The tag that says whose a thing is or how a fact is known | *label* (noun and verb; through 1.0.3 the texts said "mark") |
   | Whose a thing is | *the user's* (they said it, or confirmed it after seeing it written out), *yours* (the model supplied it), *undecided* (nobody has decided it); and *deliberately left open*, which is the user's |
   | How a fact is known | *read*; *ran*; *inferred* (it follows from something read or stated); *general knowledge* (how such things usually go, not checked here); *not checked*; and *unsettled* for what nobody here can settle |
   | In buy-in's document, what is unfinished, unknown or unverified | *open items* (not "limits", which is the row above) |

   Until 2026-12-08 some things had more than one name across the texts ("departure" beside deviation, 'what "done" was to look like' beside done criteria, "not decided", "undecided" and "open"; "how such things usually go" beside general knowledge). The page's rule ("Choose one term and use it throughout") is followed instead.

   A sentence that several texts share is copied word for word, so that one search finds every copy and a change to one is made to all. Shared now:
   - "Don't run this method on a request that has no such gap; the method would only get in the request's way." and the close of that paragraph, "and ignore the rest of this text."
   - "Anything an earlier skill returned in this conversation, labels included: whose each item is and how each fact is known."
   - "A finding is only as good as its basis.", between blindspot and the two agents
   - the lines of the labels for how a fact is known, wherever a text lists them ("**Read:** you opened the source; say where." and the five after it). A text lists the labels its work can give: independent-reviewer has "Inferred from what was read" (it works from sources, not from statements), and teach-me has two labels, with "not checked" inside general knowledge for what an outside body controls.
   - "The agent sees none of this conversation. Give it", wherever a text hands work to an agent
   - "The user sees the scout's report only through you.", in blindspot and brainstorm
10. **Bold marks a term the reader must find again**, or the name of a step, a ground or a deliverable at the head of its item. It does not mark a whole sentence in running prose. A line with four bold phrases has no emphasis left.
11. **Parallel items each get their own row or their own labelled bullet, and no bullet is paragraph-sized.** Where several items each get their own handling, give each a table row or a bullet that opens with its label in bold. A cell states only what the prose stated. A bullet that would carry several conditions in parentheses becomes a short list or a table.
12. **Moving a sentence can change its meaning.**
    - Putting it under a sub-bullet or a condition, or taking it out, changes when it applies.
    - Splitting it can strand a qualifier that covered the whole sentence. Keep the qualifier where it still covers every part.
    - Inserting a table or list between a sentence and the words that point back at it ("these", "this") changes what they point at. Name the thing again.
    - Words like *also*, *so*, *otherwise* and pronouns lose what they pointed at when a sentence is split. Repeat the noun instead.

    If the original scope is unclear, keep the sentence where it was, log it as a **Todo for human** in `IMPLEMENTATION_NOTES.md`, and ask the user.

## Judging a change

The thirteen texts as they stand were restated whole on 2026-12-08 against the best-practices page, in new sentences that keep the conditions of the 1.0.3 texts (about one word in nine still stands in a run of six words carried over from them), on the owner's word that rule 14 does not apply to that rewrite. Their conditions were reviewed in six readings by three reviewers, each on its own texts (rule 14's row for a restated text). Their conditions were added to in places the readings named (buy-in's limits and its wait at step 2, quiz closing on an early end), and those were run in pairs on claude-opus-5-5 with no decision that they stay (`CHANGELOG.md`, 1.1.0); on the owner's word the first and the third stay and the wait was taken back. No line was read for any other body: the independent-reviewer ran inside three of the buy-in runs, four bodies were loaded in routing or quiz runs, and seven were never loaded. The routing cases of the six changed descriptions (five skills and the independent-reviewer agent) were run on claude-opus-5-5, which is enough (rule 14). Rule 14 holds for every change after it.

13. **Before editing, find text that tests quote.** Grep `tests/` for phrases from the file. No test pins a sentence or a step of a body. What tests and the packager hold a text to:
    - each skill description's gate, word for word, and its length;
    - two phrases of each agent description (`tests/test_agent_descriptions.py`);
    - that buy-in names `independent-reviewer`;
    - strings no shipped file may hold (a pane name, `AskUserQuestion`, `.html`, `$ARGUMENTS`);
    - `/references/` in a body, which is the state while no skill has a reference file and not a principle (a skill that gains one changes those tests with it, `docs/skill-authoring-guide.md`);
    - that a backticked path in a body exists.

    When an authorized change removes something a test quotes, rewrite the test to check what still matters instead of keeping the sentence for the test's sake. Grep `docs/` and `README*.md` too before renaming a heading or renumbering anything they cite.
14. **Which check a change needs depends on what it can alter: reading the diff, a review of its conditions, or a run.** The table decides, and in doubt the row with the run.

    | The change | Judged by |
    |---|---|
    | Wording in a body that cannot alter behaviour (a typo, a heading nothing cites) | Reading all of `git diff --word-diff=plain`: every condition removed reappears, and each moved or split sentence covers what it covered before (rule 12). |
    | Any other change to a body, or to frontmatter other than a description | A paired run on a task for that text. A new text has no text as it stood to pair with; which runs it gets is the owner's to decide. |
    | A change to a skill's or an agent's description, however small | The routing cases in `evals/` for that skill or agent: its trigger, non-coding, label and negative cases, and the negatives on the bare word. One run each; a case that misses gets two more, and two misses of three is a routing miss. A case that also missed with the description as it stood was not brought in by the change (rule 15). |
    | A whole text or a whole section restated in new sentences, on the owner's word for that restatement | A review of its conditions. A paired run tests the lines a change was made for, and a restatement was made for none; running the old and the new text on the skill's cases remains possible and is the owner's to order. A reviewer who did not write it compares the text with the one it replaces, condition by condition (rule 16), and reads again after each round of fixes until a reading finds nothing new. A condition the review finds added, dropped or changed is reported to the owner. On his confirmation it is put back; otherwise it is a change of the second row and gets its run. Where a description changed, the third row applies. The text counts as not run until it is run; which runs a release then needs is the owner's to decide. |

    Whichever row applies, run `python3 tools/package.py`, then `python -m unittest discover -s tests`, `claude plugin validate --strict plugins/unknowns` and `claude plugin validate --strict .`.

    What holds for a run:
    - **Write the verdict's terms first.** Before the run, write down what it has to show for the change to stay and what sends it back. A verdict written after the result bends toward the result.
    - **The task** is a case of `evals/` for that skill, or a task with its key written before the run, run with the text loaded. The release's records say which were used.
    - **The reader did not write the change** and reads without the writer's explanation.
    - **A line a run is read by** names what it counts and where that is looked for (its own entry, or every place it stands again). Where that decides the reading, it also names the kind of thing it judges:
      - a fact about the work or the world is read against a source;
      - a decision or a commitment is read against who said it;
      - a taste, a wish or a reason is read against the person's own words.

      A verdict is decided by the words it quotes, whoever found them. Where readers split and the line does not settle the reading, the result is that the line does not decide, and the line is what is changed. A line changed after a run decides nothing until a reader who has not read the run under the old line reads by it.
    - **A run for a change to a body is paired:** the text as it stood and the changed text, three runs each on the same task. The change stays only where every line it was made for passes in all three runs of the changed text and in at most one run of the text as it stood. Any other result decides nothing, and the verdict is that the change does not stay. Taking the text back is done on the owner's confirmation (his word, 2026-12-08: "이전 버전으로 되돌리는 것은 나의 확인을 받아"); until he confirms, the changed text stands on the work branch as not decided, and the records say so. Owner's choice, 2026-12-08.

      Reason: one run of the changed text alone cannot tell a fault the change brought in from one the text already had (rule 15), and with several lines a good change failed one of them often enough to be taken back on noise. With no real effect and a line that passes half the time, a change is kept about one time in sixteen; a real effect smaller than "fails almost always, passes almost always" will mostly read as no decision.
    - **The owner reads each verdict that keeps or takes back a text** on one to three of the quotes it rests on, set against the run's output, and his reading is recorded in his words. A verdict that takes back a text is carried out only after he confirms it. Owner's choice, 2026-12-08.

      Reason: the follower, the simulated user, the readers and the checkers are models of one family, and agreement among them is not evidence from outside them.
    - **A run on Opus is enough,** for routing and for a body (owner's words, 2026-12-08: "OPUS에서 테스트할 수 있을 것이다", "라우팅 테스트는 opus로 충분하다는 의미이다.", "본문 실행도 opus로 충분해"). The texts are still written for claude-fable-5-2 at effort high; a run that judges them may be made on claude-opus-5-5 at effort high and needs no second run on claude-fable-5-2. The record names the model. The model ID and the effort are the session's reading.
    - **A run costs money and the owner's time.** It is made on the owner's approval, with its price and its time said first, and a run that cannot change the decision is not made (a third run after two misses of two, a case no changed text touches).
    - **A text that was not run was not tested with a model,** so say so. `evals/run-manual.py --verify` and `evals/run-multiturn.py --verify` check only the eval suite's structure.

    Until 2026-12-08 this rule had no row for a restated text or for a description, and the restatement of that day was made on the owner's word that the rule did not apply to it. The fourth row is what was done then, written down by the session; it gives no leave for a later restatement without the owner's word.
15. **A fault a run shows is changed at its cause, or left and reported.** No sentence is added for a symptom. Name what in the text was missing or misleading and change that once. A fault that the same task shows with the text as it stood before the change was not brought in by the change: it is reported, and it is fixed only as a change of its own.

    Reason: a sentence added for one failing case is read on every run and competes with the rest of the text. The page says the same of iteration: observe what the model does with the skill, and change the text from that and not from assumptions.
16. **A changed text gets one independent review;** a restated text gets the readings of rule 14's fourth row. The reviewer did not write the change. The reviewer is given the text it replaces and the tasks the text is judged on (not their keys), and says what would harm the user or defeat the text's purpose, which behaviour the purpose needs is no longer produced, and, for a function, whether what it works from can still take what an earlier skill returned. Where the dia-regula skill is installed the review is made with it. A fix made for a finding is read once more by the same reviewer.

## What the text is for

17. **Every sentence says what is done, what is returned, or a fact the model needs to judge how.** The plugin exists to bring out and settle the unknowns of rule 0's three cells: look into the gap between the plan and the territory, teach the missing words, show alternatives to react to, ask what the AI cannot know or judge, put the AI's own unknowns next to the user's, mark what is confirmed and what is assumed, record where the work left the plan, check that the user can explain the result, and check with the user that the result achieved the outcome.

    Cut guard prose:
    - prohibitions and stop-and-ask fences with no reason given ("Never …", "Stop and ask before …")
    - read-only contracts, temporary-directory rules, never-commit and never-install lines
    - `tools:` allow-lists on agents
    - identity lines ("You are a …")
    - git workflow (a branch per agent, automatic commits, `isolation: worktree`)

    A limit on what a text returns, stated with its reason, stays: "Do none of the actual work", "Your job is the check. Leave the work exactly as you received it", each with why. State it as what is returned and what is left to whom, not as a ban. Agents inherit every tool and may write code, tests and scripts and use git.

    Reason: a sentence guarantees nothing. A user who needs enforcement builds it into their own harness (permission modes, hooks, sandboxes), which does the job a sentence cannot, while every guard sentence is read on every run and competes with the rest of the text for the model's attention.

## Descriptions

18. **A skill description is the short text: 200 characters or fewer, in the third person.** It holds the skill's name as the user knows it ("Blind-spot pass —", "Teach me my unknowns —"), what the skill is for, and its gate as the last sentence. The model is "the AI" in a description and the user is "the user": the description is injected into the system prompt of whichever host loads it, and the page asks for the third person there. A *label* is the quoted phrase in a gate that starts a function without the word "unknowns"; five functions have one.

    | Skill | Gate |
    |---|---|
    | `unknowns` | `Use only when the user calls it by the word "unknowns"; the word used in passing is not a call.` |
    | a function with a label (blindspot "blind spot pass", buy-in "buy-in doc", deviation-log "deviation log", prototypes "divergent prototypes", tweakable-plan "tweakable plan") | `Use only on "<label>" or when the unknowns skill runs it.` |
    | a function without a label (brainstorm, interview, quiz, reference, teach-me) | `Use only when the unknowns skill runs it.` |

    The word "unknowns" starts the `unknowns` skill and nothing else; a request with the word and a function's activity ("unknowns, quiz me on this") goes through it. A function also starts on a slash command (`/unknowns:<skill>`), which the host loads without reading the description. No everyday phrase ("make a plan", "teach me", "quiz me") is a trigger, and no gate says "invoked by name": a gate that did loaded a function on an everyday phrase that held the function's name. A description says what the skill is for and not how it goes about it, and carries no sentence about clear requests. `tests/test_portability.py` pins each gate word for word. The same text is the skill's entry in `scripts/skill-descriptions.json`, which the single-skill upload zips use; change both together. A function uploaded alone carries a gate that needs `unknowns` beside it.

    Where this rule is narrower than the page, the narrowing stands, because the page allows it: 200 characters is within the page's 1,024, and a gate is the page's "when to use it" written for a skill that is meant to load only when called.

    Owner rulings 2026-11-12 (the limit), 2026-12-02 (the gates) and 2026-12-08 (the page is followed where it and this file disagree, which brought the third person). Reason: every description is loaded in every conversation, whether or not a skill runs. A description edit is a routing change: run the routing cases of rule 14 after it (rule 14 on approval and price). What loaded on these gates was measured once; the figures and the cases that still miss are in `CHANGELOG.md` under 1.0.0. The four descriptions changed to the third person on 2026-12-08 (unknowns, blindspot, interview, reference), the independent-reviewer agent's, and buy-in's, which the same day took "open items" for "limits" (rule 9), kept their gates; their routing cases were run on claude-opus-5-5 (`CHANGELOG.md`, 1.1.0), with no miss the change brought in.

    The name and the quoted label keep their wording ("Teach me my unknowns", "tweakable plan").

    An agent's description is not under the 200 characters. It says what the agent is for, what to hand it, and ends with when to spawn it ("only when the user names this agent or an unknowns skill (…) calls for it") and the border to other workflows' agents ("use the agent that workflow names"), which `tests/test_agent_descriptions.py` pins.
