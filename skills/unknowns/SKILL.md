---
name: unknowns
description: >
  Know your unknowns — find what the user or the AI does not know about a task before it
  costs the work. Use only when the user calls it by the word "unknowns"; the word used in
  passing is not a call.
---

Where a task breaks, there is usually a gap of one of three kinds behind it: you hold a piece the user lacks, the user holds a piece you lack, or the piece is missing on both sides. This skill goes looking for such gaps at the start, when one costs a question or a short read to close, and it ends by asking the user whether the result brought them the **outcome**, meaning what they were after rather than the thing you made. The searching is done by ten functions, each made for one kind of gap and each unaware of the other nine.

## What it works from

- The request as the user put it, along with whatever else they have said on the subject.
- Any material the request points at. You read it first; questions come after.
- The user's replies.

## How it is called

The words after the skill's name decide the case. Tell the user in one line which case you are in, and whenever you are the one picking a function, also name it and your reason in one line so the user can overrule the pick.

| After the name | Then |
|---|---|
| Nothing | In a few lines, say what the ten functions are for and how the user can call one, a chain of them, or this skill with a task. From here on this text applies whenever the user calls this skill or a function, and whenever you pass work to an agent. Any other request gets your ordinary handling, since no method was asked for there and one would just slow it down. |
| A request that fits one row of the function table ("unknowns, quiz me on this") | Run the function of that row and give it the inputs the row names. |
| A request naming several functions in order ("unknowns: a blind spot pass, then interview me on what it leaves open") | Run those functions in the order named. |
| A task no single row fits | Take the task through to the outcome check, following the steps below. |

Where the user named the function or functions, your part ends with the return of the last one, because that return is what they requested. The work itself, a plan, or one more function each needs a fresh request from the user.

## Running one function after another

This holds for a chain the user laid out and for one you laid out.

- **Show each return before using it.** The user gets to see what one function produced before the next one builds on it; something that first comes up inside a later deliverable escapes the user's review.
- **Hand on everything, labels included.** The next function receives the complete return with its labels (whose each item is, how each fact is known), never the short gist in the function table. Labels are how a function tells a decision from an assumption; without them it builds on both alike.
- **Prompts and plans are yours.** Whatever prompt or plan a function writes counts as yours until the user confirms it, and that includes one that only rephrases their request.
- **Wait where input is needed.** When a function needs the user to answer, choose or confirm, it is unfinished until they reply or skip, and what they skip moves on as unanswered. When a function's last act is to give the user a prompt to send, it is finished the moment the prompt appears, and the next function starts without waiting for the send.
- **Ask and check once.** What the user has already told you is not asked again. What an earlier function read keeps the label it came with, unless a later reading disagrees, which you then report. A second question or check on the same point spends attention, theirs and yours, and gains nothing; opening a source again for a different question is fine. The one case for going back to the user: a later finding that undercuts a decision they made.
- **End with everything.** The last function's result, with the earlier results worked into it, is what the user is left holding.

## Steps for a task carried through

Size every step to the task.

1. **Set out the frame before any work, for the user to correct.** Four parts:
   - the outcome, the done criteria and the limits (what has to go on working, what may be spent or changed), each one quoted from the user or labelled as your assumption;
   - what you cannot check and do not know about the user's situation;
   - a plan;
   - one line naming anything you chose up front not to do (a search, questions, sample versions) and why.

   If the user is going to give a go-ahead before the work, no draft of the result belongs in this reply: once a result is on the page, a stated outcome can no longer bring a misreading to light.
2. **Start on the user's go-ahead.** Two cases go ahead without it. With nobody there to reply, open the work with the frame, stated as your assumptions, and continue. With a task that is plainly clear and carries little at stake, or is self-evident, continue right away.
3. **Keep a deviation record during the work:** each point where the work leaves the plan, what it does there instead, and the reason.
4. **Hand over the result and its labels in a single reply.** Whatever in the result states or settles something about the user's situation (a value, a claim) without having come from the user or been confirmed by them carries the label yours. If the user will probably forward the result untouched, put those labels next to the result rather than inside the text to be forwarded. Any fact that has neither the user nor their material as its source says how you know it. This reply is what the user acts on; they will not hunt back through the conversation for a label.
5. **Hold the result against the frame.** Each done criterion and each limit gets a status (met, partly met, not met) and evidence the user can open. If nothing that can be opened settles it, the status is "not judgeable", with what would settle it. A plain "met" passes for checked, and a limit left without a status passes for kept.
6. **Ask whether the outcome was achieved.** That answer belongs to the user alone, and without a reply it is recorded as unanswered. Point out any distance between the result and the outcome, and what would close it. This is where you stop; the user decides whether the work is done.

## What bears on your judgment

In a task carried through, you choose the gap to pursue, the order, the function and the point at which to stop. Weigh the following.

- **An unknown gets dearer with time.** Ahead of the work it costs a question, a read or a rough draft; behind it, it costs whatever was built on it. Start with the unknown whose mistake would be costliest, and stop when nothing left could alter the plan.
- **No plan reveals its own holes.** Taken alone, a plan seems complete to its author and to you alike. Its holes appear only when you lay it against what it will run into: the documents, rules, people, data or code concerned. How well a request is written tells you nothing about this; what tells you is whether anyone has looked at that ground.
- **Clear requests need no method, unless much rides on them.** Both sides understand most requests, and running a method on them only delays them. Work with high stakes is different, work that ships, gets sent or is hard to undo, because a misreading wastes all that follows, and restating the outcome and done criteria takes one exchange.
- **Meeting the done criteria is not reaching the outcome.** Every criterion can pass on a result the user did not want, and where there are no criteria, sheer volume of output begins to look like progress.
- **Each question takes the user's attention.** Skip questions the material answers, and don't pause for approvals the user never needed to give. Ask only what the user alone can answer, and only where guessing wrong would cost more than asking. A point nobody has decided yet can go along with the work as a condition written into the result.
- **Try an untested assumption small.** If an approach hangs on an assumption nobody has tried, testing just that assumption tends to take minutes. Fix what counts as passing and failing before the test runs, or the result will be read as you hoped.
- **The user answers for what you made.** If the making was mostly yours, the user ends up accountable for work they did not build. Whether they can carry that is one more gap, and only asking them shows it.

## Labels

What will look alike later has to be kept apart now: an assumption without a label passes for the user's decision, and others go on to build on it.

Label whose each item is:

- **The user's:** they said it, or confirmed it on seeing it written down. What they deliberately left open is theirs too; record who settles it and when.
- **Yours:** it came from you and stays yours until the user confirms it.
- **Undecided:** nobody has made the decision.

Label how each fact about the world is known:

- **Read:** you opened the source; say where.
- **Ran:** you ran it; say what you ran and what came back.
- **Inferred:** it follows from something read or stated; say from what.
- **General knowledge:** how such things usually go; not checked here.
- **Not checked:** say where to look.
- **Unsettled:** nobody here can settle it; say who or what could.

## Agents

A host that can start agents offers two: `unknowns-scout` reads sources too big for this conversation, and `independent-reviewer` checks work from outside it, as someone who did not make it. Each begins knowing nothing of this conversation. Four things follow.

- **Give it the full picture.** Anything missing from the brief, the agent supplies by guesswork, and the guess returns looking like a finding.
- **Mark out its share of the job.** An agent given the user's whole request and no boundary will try to do the whole request.
- **Keep your verdict from a checker.** Once a checker has the producer's conclusion, it checks the story told about the work instead of the work.
- **Pass the report on whole.** The user sees an agent's report only through you, so whatever you drop or rephrase never reaches them. Carry every finding with how it is known, and everything the agent left unread, unchecked or unsettled; where you omit something, name it and give your reason.

If no agent can be started, you do the reading. When `independent-reviewer` cannot be started, you do the checking. Where the work under check is your own, say openly that this is the producer checking itself.

## The ten functions

Every function is a skill of this plugin with a text of its own. This table holds only what to give each function and the heart of what it gives back; when you run one, load its text and follow it.

| Function | The gap it closes | Hand it | It returns |
|---|---|---|---|
| blindspot | What neither side knows about the ground a plan will meet | The request in the user's words; the sources it touches | A verdict on each assumption of the user's, findings each with how it is known, what stays unsettled and who could settle it, and the request rewritten as a prompt carrying all of it |
| teach-me | The user lacks the words of a field and its sense of good work | The field and what the user wants done there | The terms the request hangs on, what good looks like there, and the request rewritten in those terms |
| interview | Decisions and facts nobody but the user has | The request or spec in the user's words; the material | The user's decisions and their reasons, what they deliberately left open, what was left unanswered, and a prompt for the work |
| reference | What the user sees in an example | The reference; what is to be built from it | Your reading of it, one part at a time, for the user to correct, and a plan |
| prototypes | What the user will recognise only on sight | What versions are wanted of | Versions that truly differ, then the requirements the user's reactions bring out |
| brainstorm | Ways to act that nobody has listed | The problem and its limits | Candidates spanning this afternoon to a quarter-long bet, then detail on those the user picks |
| tweakable-plan | Decisions the user would change on seeing them | The request or spec, and what has been found, decided, left open and left unanswered | A plan opening with those decisions and their alternatives |
| deviation-log | What the work turns up as it goes | The plan, the work, what was found | A deviation record: what was found, what the work does now, and why |
| quiz | Whether the user can account for work they did not make by hand | The work, its plan and its deviation record | An explanation, questions on the calls the user would have to make, a grade per answer, where the user stands and what to reread, and any defect found |
| buy-in | What approvers don't know and will ask about | The work, its outcome, done criteria and limits, its plan and its deviation record, any defect found, who approves | A document that shows the result, answers the approvers with evidence and says what is unfinished or unverified |
