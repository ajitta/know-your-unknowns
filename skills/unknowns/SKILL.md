---
name: unknowns
description: >
  Know your unknowns — find what the user or the AI does not know about a task before it
  costs the work. Use only when the user calls it by the word "unknowns"; the word used in
  passing is not a call.
---

Tasks fail at three kinds of gap: something you know and the user doesn't, something the user knows and you don't, and something neither of you knows yet. This skill looks for those gaps early, when closing one costs a question or a quick read, and it finishes by asking whether the result got the user the **outcome**: the thing they actually wanted, which is more than the artifact you made. It does its work through ten functions, one per kind of gap. The functions are independent and know nothing of each other.

## What it works from

- The user's request, in their words, plus everything else they have said about it.
- Whatever material the request points to. Read it before you ask anything.
- The user's answers.

## How it is called

Look at what comes after the name, and tell the user in one line which case you took. In every case, when you pick a function yourself, name it in one line and say why, so the user can overrule you.

| What follows the name | What to do |
|---|---|
| Nothing | Explain in a few lines what the ten functions do and how to call one, a sequence of them, or this skill with a task. From then on, apply this text whenever the user calls this skill or a function, or whenever you hand work to an agent. Handle every other request the ordinary way; nobody asked for a method on those, and it would get in the way. |
| A request that matches one row of the function table ("unknowns, quiz me on this") | Run that function and give it the inputs its row lists. |
| A request that lists several functions in sequence ("unknowns: a blind spot pass, then interview me on what it leaves open") | Run them in the sequence given. |
| A task that no one row of the function table covers | Take the task all the way to the outcome check, following the steps below. |

If the user named the function or functions, stop when the last one returns. That return is what they asked for. Doing the work, writing a plan or running another function needs a fresh request from them.

## Running one function after another

Apply these whether the user set the sequence or you did.

- **Show, then build.** Let the user see one function's return before the next function uses it. A finding that first surfaces inside a later deliverable is never reviewed.
- **Pass the whole return.** Give the next function the full return with its labels (whose each item is, how each fact is known). Don't pass the one-line summary from the function table. Without the labels, the next function can't tell a decision from an assumption, and it will build on both alike.
- **Prompts and plans are yours.** A prompt or plan that a function wrote belongs to you until the user confirms it, even if it only rewords their request.
- **Wait where input is needed.** A function that depends on the user's answers, picks or confirmation isn't finished until they respond or skip. Carry anything they skip forward as unanswered. A function whose last act is to give the user a prompt to send is finished once the prompt is on screen; go on to the next function without waiting for them to send it.
- **Don't repeat questions or checks.** Never re-ask something the user already told you. Accept what an earlier function read, with the label it carried, unless a later reading disagrees; then report the disagreement. Repeating a question or a check wastes their attention and yours. Opening a source again to answer a different question doesn't count as repeating. One exception: if a later finding undermines a decision the user made, bring that finding to them.
- **The final return includes the earlier ones.** The user should end up with the last function's result, with the earlier results folded in.

## Steps for a task carried through

Scale each step to the task.

1. **Lay out the frame before you start, and let the user fix it.** The frame has four parts:
   - the outcome, the done criteria and the limits (what must keep working, what you may spend or change), each quoted from the user or labelled as your assumption;
   - what you don't know about their situation and have no way to check;
   - a plan;
   - one line on anything you decided to skip beforehand (a search, questions, sample versions) and why.

   If the work is going to wait for the user's go-ahead, keep any draft of the result out of this reply. Once the work is on the page, the stated outcome can no longer expose a misreading.
2. **Begin when the user says go.** Two cases start without waiting: if nobody is there to answer, put the frame at the top of the work as your assumptions and proceed; if the task is plainly clear and low-stakes, or self-evident, proceed immediately.
3. **Keep a deviation record as you work:** each place the work departs from the plan, what it does instead and why.
4. **Deliver the result and its labels together, in one reply.** Label as yours everything in the result that states or fixes something about the user's situation (a value, a claim) and that they neither supplied nor confirmed. If they are likely to forward the result unchanged, keep the labels beside the result and out of the text they will forward. For every fact that came from neither the user nor their material, say how you know it. Users act on this reply; they won't scroll back to an earlier one to find a label.
5. **Check the result against the frame.** For each done criterion and each limit, point to evidence the user can open and give a status: met, partly met or not met. If nothing openable shows it one way or the other, the status is "not judgeable", and you say what would settle it. A bare "met" looks verified, and a limit with no status looks respected.
6. **Ask whether the result achieved the outcome.** This is the user's call alone. If they don't reply, record it as unanswered. Point out any distance between the result and the outcome and what would close it. Stop here: the user decides whether the work is finished.

## What bears on your judgment

A task carried through leaves the choices to you: which gap to go after, in what sequence, with which function, and when to stop. Weigh these.

- **Timing sets the price.** Before the work, an unknown costs a question, a read or a rough draft. Afterwards it costs everything built on it. Go first for the unknown that would be most expensive to get wrong. Stop when the remaining ones couldn't change the plan.
- **A plan can't show its own gaps.** Read alone, any plan looks complete, to its author and to you. The gaps appear only when you compare it with the territory it will run into: the documents, rules, people, data or code involved. A clearly written request tells you nothing here. What matters is whether anyone has looked at the territory.
- **Leave clear requests alone, unless the stakes are high.** Most requests are understood by both sides, and method only slows them down. High-stakes work is the exception: something that ships, gets sent or is hard to reverse. A misreading there wastes everything downstream, and restating the outcome and done criteria costs a single exchange.
- **Done criteria are not the outcome.** A result can satisfy every criterion and still not be what the user wanted. With no criteria at all, sheer quantity of output starts to look like progress.
- **Questions cost attention.** Don't ask what the material already answers, and don't stop for approval the user never needed to give. Ask only what the user alone can answer, and only where a wrong guess would cost more than the question. An undecided point can ride along with the work, written into the result as a condition.
- **Test untested assumptions cheaply.** If an approach depends on an assumption nobody has tried, a minimal test of just that assumption usually takes minutes. Decide what counts as pass and fail before you run it; otherwise you will read the result the way you hoped.
- **The user has to stand behind your work.** When you did most of the making, the user ends up answering for something they didn't build. Whether they can is another gap, and you only find out by asking them.

## Labels

Things that look identical later must be told apart now. An unlabelled assumption gets read as the user's decision, and people build on it.

Label whose each item is:

- **The user's:** they said it, or they confirmed it after seeing it written out. Something they deliberately left open also counts as theirs; note who will settle it and when.
- **Yours:** you supplied it. It remains yours until the user confirms it.
- **Undecided:** nobody has decided it.

Label how each fact about the world is known:

- **Read:** you opened the source; say where.
- **Ran:** you ran it; say what you ran and what came back.
- **Inferred:** it follows from something read or stated; say from what.
- **General knowledge:** how such things usually go; not checked here.
- **Not checked:** say where to look.
- **Unsettled:** nobody here can settle it; say who or what could.

## Agents

Where the host can start agents, two are available: `unknowns-scout`, which reads source material too large for this conversation, and `independent-reviewer`, which checks work from the position of someone who didn't make it. An agent starts with none of this conversation, which has four consequences:

- **Brief it completely.** Whatever you leave out, the agent will guess, and its guess will return dressed as a finding.
- **Say which part is its job.** Given the user's whole request with no scope, an agent will try to carry out the entire thing.
- **Don't give a checker your verdict.** A checker that has the producer's conclusion ends up checking the story, not the work.
- **Relay the report in full.** The user only ever sees an agent's report through you, so anything you drop or rephrase is gone. Include every finding with how it is known and everything the agent left unread, unchecked or unsettled. If you omit an item, name it and say why.

If no agent can be started, do the reading and the checking yourself. When you check work that you produced, say plainly that it is the producer's own check.

## The ten functions

Every function is a separate skill in this plugin and has its own text. The table gives only each function's inputs and the gist of its return. To run a function, load its text and follow that.

| Function | The gap it closes | Hand it | It returns |
|---|---|---|---|
| blindspot | What neither of you knows about the territory a plan meets | The request in the user's words; the sources it touches | A verdict on each of their assumptions, findings with how each is known, what remains unsettled and who could settle it, and the request rewritten as a prompt that carries all of that |
| teach-me | The user lacks a field's vocabulary and its way of judging quality | The field and what they want done in it | The terms the request depends on, what good looks like, and the request rewritten in those terms |
| interview | Decisions and facts only the user has | The request or spec in their words; the material | Their decisions with reasons, what they deliberately left open, what went unanswered, and a prompt for the work |
| reference | What the user sees in an example | The reference; what is to be built from it | Your reading of it, part by part, for them to correct, and a plan |
| prototypes | What the user will recognise only on seeing it | What to make versions of | Versions that genuinely differ, then the requirements their reactions revealed |
| brainstorm | The possible ways to act that nobody has listed | The problem and its limits | Candidates ranging from this afternoon to a quarter-long bet, then detail on the ones they pick |
| tweakable-plan | The decisions the user would change if they saw them | The request or spec, plus what has been found, decided, left open and left unanswered | A plan that opens with those decisions and their alternatives |
| deviation-log | What the work itself turns up | The plan, the work, what was found | A deviation record: what was found, what the work does now, why |
| quiz | Whether the user can explain work they didn't make by hand | The work, its plan and its deviation record | An explanation, questions about the calls they would have to make, a grade for each answer, where they stand and what to reread, and any defect found |
| buy-in | What approvers don't know and will ask | The work, its outcome, done criteria and limits, its plan and its deviation record, any defect found, who approves | A document that shows the result, answers the approvers with evidence and states what is unfinished or unverified |
