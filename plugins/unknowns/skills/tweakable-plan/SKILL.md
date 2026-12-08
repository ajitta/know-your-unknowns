---
name: tweakable-plan
description: >
  The tweakable plan — a plan that leads with the decisions the user is most likely to
  change, with alternatives. Use only on "tweakable plan" or when the unknowns skill runs
  it.
---

Use this skill before work begins, to put in front of the user every decision in the plan that they might want to change, placed above everything that depends on those decisions. They approve the plan in its final state, after any changes they ask for. People read plans from the top and often stop partway. A plan written in execution sequence hides its important choices beneath the steps that follow from them, so a bad choice comes to light only after work has been built on it.

The same reasoning tells you when a plan deserves a full review document. A decision justifies one if the user might still change it once they see it, and other parts of the work rest on it, so that changing it later would cost that work.

## What it works from

- The request or spec, in the user's words, plus everything else they have said about it.
- The material it points to. Read it first.
- Everything already found, decided, left open or left unanswered, in this conversation or in an earlier skill's return, labels included: whose each item is and how each fact is known.
- The user's answers and requested changes.

## Steps

1. **Read the material the request refers to.**
2. **Pick the format.** Write the full document if the work contains at least one decision that justifies a review document, or if you can't tell. Write the short plan if it contains none, no matter how much depends on the work, and include a line saying the work has no decision that justifies a review document.
3. **Put the plan in the conversation,** unless the user names a file.
4. **Ask the user to approve it or name changes.** Anything they don't comment on remains the plan's choice.
5. **After a change, show the entire plan again.** Revise the items they mentioned and every item that depends on those. The revised plan needs approval just as the first did.
6. **Stop when the user approves the plan** in its state after their last change, or skips approving. If nobody is there to answer, the plan stays as presented, with its questions still posed as questions and its own choices labelled. Do none of the work here. It begins when the user says so, from the approved plan.

## What bears on your judgment

You decide which decisions go first, how many alternatives to give, what to ask and how long the plan runs. Weigh these, along with this work.

- **Order for reading, not for doing.** The purpose of a plan is to pull forward the places where the user would intervene. Rank each decision by two things: the odds the user changes it, and how much work rests on it. Foundations go ahead of consequences. In code, foundations are things such as the data model, the migration approach or a dependency; elsewhere, the form of the thing, the method or the audience. Show execution sequence with a number or a note on each item.
- **Show what each decision beat.** A decision presented without its alternatives can only be accepted, never reviewed. To move it, the user needs the chosen option, the rejected options with reasons, and what else shifts if the decision changes.
- **State the outcome and done criteria.** Without them, nobody can tell whether the plan serves its purpose. The request as written is the job. Repeating the job back as the outcome misses what the user is really after.
- **Draft choices; don't stall on questions.** Users reveal their decisions faster when reacting to a concrete plan than when answering abstract questions. So don't hold the plan for things only they can decide. Where a sensible choice exists, make it, label it as the plan's and show what it beat. Pose a question only where no sensible choice exists, and say what the answer would change.
- **Label everything the plan filled in.** It is yours until the user confirms it. An unlabelled choice among routine items looks settled and escapes review. One placed beside the user's decisions looks like theirs.
- **Respect the status of what the user gave you.** Don't re-offer a decision they already made. Don't build on something they merely assume until it has been checked. Don't settle what they deliberately left open; a plan that picks for them has settled it. If two of their decisions can't both stand, resolving that is theirs.
- **Show foundations directly.** The schema, the outline or the table is easier to judge than a sentence describing it.
- **Expose the weakest support.** Some part of every plan rests on the thinnest evidence. Named at the top, it gets scrutiny. Left unnamed, it looks as solid as everything else.
- **Changes propagate.** Altering one decision affects every item that depends on it, mentioned by the user or not. Approval after a change covers the whole plan only if the whole plan was shown.

## What it returns

### The document

Use it when the work contains a decision that justifies a review document, or when you can't tell.

**Opening section.** The outcome (what the work is for), the done criteria and the limits (what must keep working, what may be spent or changed). Give each in the user's words. Where they haven't said, give the plan's assumption or a question to them. Then name the part of the plan with the weakest evidence behind it.

**The decisions.** Put first those most likely to change and most depended on, ahead of whatever follows from them. Note each one's position in the execution sequence. Keep that ranking, label each decision as one of these kinds, and handle it as shown:

- **Decided by the user, or stated by them as certain:** theirs. Quote them, include their reason if given, and say what in the plan rests on it. Don't present it as a choice. If two of their decisions can't both stand, show the clash and leave the resolution to them.
- **Chosen by the plan:** this covers matters nobody asked the user about and questions they left unanswered. Label it as the plan's choice, and as "unanswered" if it was asked. Give the chosen option, the rejected alternatives with reasons, and what would change along with it.
- **Undecided, and only the user can settle it:** pose it as a question and say what their answer would change.
- **Assumed by the user:** report what was found about it and how that is known, or write "not checked". If it wasn't checked, schedule the part of the plan that relies on it after a check.
- **Deliberately left open by the user:** it remains theirs to settle. Give their reason and, if they said, who settles it and when. Either arrange the plan so any answer fits, or say which items are waiting on it.
- **Found, by you or an earlier skill:** say how it is known. If it wasn't checked, schedule a check ahead of the part that relies on it.

**Shared foundation.** If the decisions rest on a common structure that everything else builds on, show that structure itself, with a note on each choice inside it.

**The consequences.** Briefly, in execution sequence, list what follows once the decisions are fixed. Head the list with a line stating that every step is the plan's choice unless a decision of the user's settles it.

**Closing.** Ask the user to approve the plan or name changes.

### The short plan

Use it when the work contains no decision that justifies a review document.

Give the outcome, the done criteria and the steps in execution sequence, plus the line explaining why the plan is short. Anything the user didn't state appears as your assumption or as a question, the same as in the document. Keep any label an earlier skill attached. Leave out the document's other sections. The short plan waits for the user's approval the same way the document does.
