---
paths:
  - "skills/**/*.md"
  - "claude-code/agents/**/*.md"
---
# Writing skill and agent text

Skill and agent text is read by the model first and by maintainers second. Since 1.0.0 the texts are written for claude-fable-5-2 at effort high. Rule 0 decides what the plugin is for, rules 1 to 6 decide what a text is, rule 17 decides what stays out of it, rule 18 decides what a description holds, and the other rules decide how a text reads and how a change to one is judged. Fix a hard-to-read passage by restructuring it, not by cutting words that carry a reason.

The numbers: rules 0, 7 to 10, 12, 13, 17 and 18 keep the number and the subject they had before 1.0.0. Rules 1 to 6, 11 and 14 to 16 are new under their numbers; the rules that stood there (the forms of a numbered step, shared sentences, rewriting many files) are in the history of this file, and a document that cites one of those numbers for its earlier subject is out of date.

## Purpose

0. **The plugin serves three of the four cells of what the user and the AI know about a task, in any domain.** The cells are the Johari window's panes, adapted: self = the user, others = the AI, and the knowledge is about the task at hand, not about oneself. The pane names below are for developer documents; shipped text (skills, agents, descriptions, the plugin README) describes each cell in plain words, and each README names the panes once, where it credits the source.

   | Cell (user : AI) | Pane | Plain words in shipped text | What happens without the plugin | What the functions do | Functions |
   |---|---|---|---|---|---|
   | known : known | **Open** | what both of you know | The request is self-evident and the AI does it well. | Out of scope. A function called on a request with no gap of its kind does the request (rule 5). | — |
   | unknown : known | **Blind** | what the user does not know and you do | The AI may build it right, but the user (or an approver) cannot judge it. | Bring out the user's or the approvers' gaps. | teach-me, quiz, buy-in |
   | known : unknown | **Hidden** | what you do not know and the user does | The user keeps correcting the AI until the result comes out. | Ask or read back what the AI does not know or cannot judge, before deciding. | interview, reference |
   | unknown : unknown | **Unknown** | what neither the user nor you know yet | Output appears, but it is unlikely to achieve the outcome. The widest cell. | Bring out both sides' unknowns: the user's and the AI's own. | blindspot, brainstorm, prototypes, deviation-log, tweakable-plan |

   The `unknowns` skill serves all three: it holds the grounds for judging which gap matters and how far to go, and it calls the function made for that gap.

   **Output** is the artifact the AI produces; the **outcome** is the achievement that matches the user's ultimate intent. A result can meet every done criterion and still miss the outcome, so the last check, made with the user, is whether the result achieved the outcome.

   Every decision about a text follows this rule. Write grounds, examples, labels and what a text returns for any domain (research, policy, events, hiring, personal decisions, code), with code as one example among several.

   Reason: an AI-assisted task goes wrong where one side does not know what the other knows, or neither knows yet. The open cell needs nothing, and every sentence of a method read there competes with the request. Two cases are kept apart. When the user calls `unknowns` with a task, its text has the outcome, the done criteria and the limits stated for them to correct before the work. When the user calls nothing, no text is loaded: for a request that is clear to both and carries weight, the short read-back lives in the line the README gives for the user's own instructions (its Scenario A) and not in a skill (owner ruling 2026-11-28).

## What a text is

1. **A text is a contract, and the grounds for judgment.** The contract says what the text is for, as a state that holds when it is done; what it works from; and what it returns. The grounds are the facts a model needs in order to choose the way itself: why the technique works, what goes wrong without it, what its result has to make possible. A function's text carries them as an opening paragraph (what it is for), `## What it works from`, `## What bears on how you …` and `## What it returns`; an agent's text says "you" in the same headings; `unknowns` has `## What bears on your judgment` and two sections of its own, `## How it is called` and `## The ten`.

   Reason: the owner's ruling of 2026-11-28, "절차를 지시로 주는 것과 근거를 주고 판단을 요청하는 것": a text gives grounds and asks for judgment, and does not force a way by instruction. A model that has the reason can meet a case the writer did not foresee; a model that has only the step repeats the step.
2. **No procedure is given as instructions.** A text holds no steps or rounds to carry out, and no count of them. A number with no ground behind it is the model's to judge. Order is stated only where the order is itself the point, with its reason ("the first one's return is shown to the user before the next builds on it, because …"). A size put on what is returned ("with a line saying …", "in a few lines") is a condition on the return (rule 3), not a step.
3. **A condition on what is returned stands at the sentence that makes the thing.** Write "their request rewritten as a prompt that carries these", not a prompt in one sentence and its conditions three paragraphs away. A condition placed away from the sentence that makes the thing tends not to hold. The same goes for what holds where an agent cannot be started, a file cannot be written or no user answers: the text says it in its own sentence at the thing concerned ("Where none can be started, the reading and the check are yours"), with no branch per host.
4. **Each of the ten functions stands alone.** It names no other function and does the same thing wherever it is called. Where another function ran before it, it speaks of "what an earlier skill returned" and takes that with its marks: whose each thing in it is and how each fact in it is known. Only `unknowns` puts functions in an order, and its table holds for each function the gap it closes, what it is handed and the main of what comes back, so a change to what a function works from or returns is checked against that function's row. A function may name the two agents and "the unknowns skill"; the agents' descriptions name the skills that call them.
5. **A request with no gap of the function's kind is simply done.** Each function's opening paragraph says so in that function's terms: the request is done, with a line saying that nothing of the function's kind was found, and nothing below applies to it. tweakable-plan is the one that differs, by the owner's ruling of 2026-11-28: where the work holds no decision worth a review document, it returns a short plan with a line saying so.

   Reason: without the sentence a function called by name ran its whole return on a self-evident request. It was run on such a request for interview and brainstorm only. A change to it is a change to behaviour (rule 14).
6. **A text adds only what a user would not think to say.** An example in a text is not the request, the subject or the material of a case the text is judged on: a pass would then show the example and not the condition. Two examples stand by ruling and are worked around in the cases instead: the chain in `unknowns` ("unknowns: a blind spot pass, then interview me on what it leaves open") and "a line to sort" in blindspot and quiz. A case judged on those texts uses another request.

## How a text reads

7. **Don't hard-wrap prose.** One line per paragraph or list item in a body; let the editor wrap it. Lines meant as separate items need a blank line or a list marker between them: consecutive lines with neither render as one paragraph. Frontmatter is the exception: a skill's `description` is a folded scalar (`description: >`) and an agent's is a literal block (`description: |`), and the tests read them in those forms.
8. **Allow only one reading.** Say who does a thing and to what. Spell out what happens when the user skips or declines ("what they pass over goes on as unanswered"), not a phrase like "never block on it". A scope word ("only", "every", "on") is as narrow as it is meant.
9. **One name per thing.** These hold in every text: *output* and *outcome* (Korean 산출물 and 성과; plain "outcome", with no qualifier); the cells in the plain words of rule 0's table (the pane names *Open*, *Blind*, *Hidden* and *Unknown* only in developer documents and once per README, credited as adapted from the Johari window); the model is "you" and the user is "the user" (an agent's text also has "your reader" and "the request's owner", since an agent does not speak to the user); whose a thing is, as theirs (the user said it, or confirmed it after seeing it stated, as `unknowns` has it), yours (the model supplied it) or not decided; and how a fact is known (read here; run here; following from what was read or stated; how such things usually go; not checked), with "unsettled" for what nobody here can settle.

   The texts of 1.0.0 were run as they stand, and some things have more than one name across them: deviation-log says "departure" where its name says deviation; buy-in says 'what "done" was to look like' where `unknowns` says done criteria; "not decided", "undecided" and "Open" all stand. Do not rename across texts in passing: a rename is a change to a body (rule 14). A new sentence uses the name its own text already uses.

   A sentence that several texts share is copied word for word, so that one search finds every copy and a change to one is made to all. Shared in 1.0.0: the opening of rule 5's sentence ("A method put on a request with no gap of its kind competes with the request"); "What an earlier skill returned in this conversation, where one ran, taken with its marks: whose each thing in it is and how each fact in it is known."; the opening of each grounds section ("… is yours to judge from what follows"); "Each thing stands in it as the kind it is"; and, between blindspot and the two agents, "A finding is worth what it rests on." and the marks for how a fact is known.
10. **Bold marks a term the reader must find again**, not a whole sentence. A line with four bold phrases has no emphasis left.
11. **Parallel items each get their own row or their own labelled bullet, and no bullet is paragraph-sized.** Where several items each get their own handling, give each a table row or a bullet that opens with its label in bold. A cell states only what the prose stated. A new bullet that would carry several conditions in parentheses becomes a short list or a table. Text that was run is not reflowed to meet this rule.
12. **Moving a sentence can change its meaning.**
    - Putting it under a sub-bullet or a condition, or taking it out, changes when it applies.
    - Splitting it can strand a qualifier that covered the whole sentence. Keep the qualifier where it still covers every part.
    - Inserting a table or list between a sentence and the words that point back at it ("these", "this") changes what they point at. Name the thing again.
    - Words like *also*, *so*, *otherwise* and pronouns lose what they pointed at when you split a sentence. Repeat the noun instead.

    If the original scope is unclear, keep the sentence where it was, log it as a **Todo for human** in `IMPLEMENTATION_NOTES.md`, and ask the user. An inconsistency that existed before a wording change is a decision about behaviour: log it the same way and leave the text as it was.

## Judging a change

13. **Before editing, find text that tests quote.** Grep `tests/` for phrases from the file. Since 1.0.0 no test pins a sentence or a step of a body. What tests and the packager still hold a text to: each skill description's gate, word for word, and its length; two phrases of each agent description (`tests/test_agent_descriptions.py`); that buy-in names `independent-reviewer`; strings no shipped file may hold (a pane name, `AskUserQuestion`, `.html`, `$ARGUMENTS`); `/references/` in a body, which is the state while no skill has a reference file and not a principle (a skill that gains one changes those tests with it, `docs/skill-authoring-guide.md`); and that a backticked path in a body exists. When an authorized change removes something a test quotes, rewrite the test to check what still matters instead of keeping the sentence for the test's sake. Grep `docs/` and `README*.md` too before renaming a heading or renumbering anything they cite.
14. **A change that can alter what a text returns, or when it applies, is judged by a run; any other change by reading the diff.**
    - Always: run `python3 tools/package.py`, then `python -m unittest discover -s tests`, `claude plugin validate --strict plugins/unknowns` and `claude plugin validate --strict .`.
    - A change of wording that cannot alter behaviour (a typo, a heading nothing cites) is checked by reading all of `git diff --word-diff=plain`: every condition removed reappears, and each moved or split sentence covers what it covered before (rule 12).
    - Any other change to a body is run: on a task for that text, with the text loaded, after writing down what the run has to show for the change to stay and what sends it back, since a verdict written after the result bends toward the result. The run is read by someone who did not write the change, without the writer's explanation. The task is a case of `evals/` for that skill, or a task with its key written before the run; the release's records say which were used.
    - A line a run is read by names what it counts and where that is looked for (its own entry, or every place it stands again), and, where that decides the reading, the kind of thing it judges: a fact about the work or the world, read against a source; a decision or a commitment, read against who said it; a taste, a wish or a reason, read against the person's own words. A verdict is decided by the words it quotes, whoever found them. Where readers split and the line does not settle the reading, the result is that the line does not decide, and the line is what is changed; a line changed after a run decides nothing until a reader who has not read the run under the old line reads by it.
    - The run is paired: the text as it stood and the changed text, three runs each on the same task. The change stays only where every line it was made for passes in all three runs of the changed text and in at most one run of the text as it stood; any other result decides nothing, and the text stays as it stood. Reason: one run of the changed text alone cannot tell a fault the change brought in from one the text already had (rule 15), and with several lines a good change failed one of them often enough to be taken back on noise. With no real effect and a line that passes half the time, a change is kept about one time in sixteen; a real effect smaller than "fails almost always, passes almost always" will mostly read as no decision. Owner's choice, 2026-12-08.
    - Each verdict that keeps or takes back a text is read by the owner on one to three of the quotes it rests on, set against the run's output, and his reading is recorded in his words. Reason: the follower, the simulated user, the readers and the checkers are models of one family, and agreement among them is not evidence from outside them. Owner's choice, 2026-12-08.
    - A run costs money and the owner's time: it is made on the owner's approval, with its price said first, and a run that cannot change the decision is not made.
    - A text that was not run was not tested with a model, so say so. `evals/run-manual.py --verify` and `evals/run-multiturn.py --verify` check only the eval suite's structure.
15. **A fault a run shows is changed at its cause, or left and reported.** No sentence is added for a symptom. Name what in the text was missing or misleading and change that once. A fault that the same task shows with the text as it stood before the change was not brought in by the change: it is reported, and it is fixed only as a change of its own.

    Reason: a sentence added for one failing case is read on every run and competes with the grounds, and the texts before 1.0.0 had grown that way.
16. **A changed text gets one independent review.** The reviewer did not write the change, is given the text it replaces and the tasks the text is judged on (not their keys), and says what would harm the user or defeat the text's purpose, which behaviour the purpose needs is no longer produced, and, for a function, whether what it works from can still take what an earlier skill returned. Where the dia-regula skill is installed the review is made with it. A fix made for a finding is read once more by the same reviewer.

## What the text is for

17. **Every sentence is part of the contract or a ground for judgment.** The plugin exists to bring out and settle the unknowns of rule 0's three cells: look into the gap between the plan and the territory, teach the missing words, show alternatives to react to, ask what the AI cannot know or judge, put the AI's own unknowns next to the user's, mark what is confirmed and what is assumed, record where the work left the plan, check that the user can explain the result, and check with the user that the result achieved the outcome. Keep a sentence only when it says what one of those returns or is for, or gives a fact the model needs to judge how.

    Cut guard prose:
    - prohibitions and stop-and-ask fences with no reason given ("Never …", "Stop and ask before …")
    - read-only contracts, temporary-directory rules, never-commit and never-install lines
    - `tools:` allow-lists on agents
    - identity lines ("You are a …")
    - git workflow (a branch per agent, automatic commits, `isolation: worktree`)

    A limit on what a text returns, stated with its reason, is part of the contract and stays: "none of the work is done here", "The check is your part and the work is not", each with why. State it as what is returned and what is left to whom, not as a ban. Agents inherit every tool and may write code, tests and scripts and use git.

    Reason: a sentence guarantees nothing. A user who needs enforcement builds it into their own harness (permission modes, hooks, sandboxes), which does the job a sentence cannot, while every guard sentence is read on every run and competes with the grounds for the model's attention.

## Descriptions

18. **A skill description is the short text: 200 characters or fewer.** It holds the skill's name as the user knows it ("Blind-spot pass —", "Teach me my unknowns —"), what the skill is for, and its gate as the last sentence. A *label* is the quoted phrase in a gate that starts a function without the word "unknowns"; five functions have one.

    | Skill | Gate |
    |---|---|
    | `unknowns` | `Use only when the user calls it by the word "unknowns"; the word used in passing is not a call.` |
    | a function with a label (blindspot "blind spot pass", buy-in "buy-in doc", deviation-log "deviation log", prototypes "divergent prototypes", tweakable-plan "tweakable plan") | `Use only on "<label>" or when the unknowns skill runs it.` |
    | a function without a label (brainstorm, interview, quiz, reference, teach-me) | `Use only when the unknowns skill runs it.` |

    The word "unknowns" starts the `unknowns` skill and nothing else; a request with the word and a function's activity ("unknowns, quiz me on this") goes through it. A function also starts on a slash command (`/unknowns:<skill>`), which the host loads without reading the description. No everyday phrase ("make a plan", "teach me", "quiz me") is a trigger, and no gate says "invoked by name": a gate that did loaded a function on an everyday phrase that held the function's name. A description says what the skill is for and not how it goes about it, and carries no sentence about clear requests. `tests/test_portability.py` pins each gate word for word. The same text is the skill's entry in `scripts/skill-descriptions.json`, which the single-skill upload zips use; change both together. A function uploaded alone carries a gate that needs `unknowns` beside it.

    Owner rulings 2026-11-12 (the limit) and 2026-12-02 (the gates). Reason: every description is loaded in every conversation, whether or not a skill runs. A description edit is a routing change: run the trigger, non-coding and negative cases after it (rule 14 on approval and price). What loaded on these gates was measured once; the figures and the cases that still miss are in `CHANGELOG.md` under 1.0.0.

    A description names the model and the user as rule 9 has it. The name and the quoted label keep their wording ("Teach me my unknowns", "tweakable plan").

    An agent's description is not under the 200 characters. It says what the agent is for, what to hand it, and ends with when to spawn it ("only when the user names this agent or an unknowns skill (…) calls for it") and the border to other workflows' agents ("use the agent that workflow names"), which `tests/test_agent_descriptions.py` pins.
