---
name: reference
description: >
  Point at a reference — read it and show the reading of it for the user to correct
  before anything is built from it. Use only when the unknowns skill runs it.
---

Use this skill when the user gives you a reference to build from. Before building anything, you show them how you understood the reference, one part at a time. They confirm or fix that understanding, and the plan for the new thing is based on the understanding as it stands after that. A reference was made by someone else for somewhere else. It records what its author needed there. It doesn't tell you why the user picked it, which parts they want, or how the new setting differs. If you never show your understanding, it goes into the build unexamined, and the user finds the mistakes later, after other work has been stacked on them.

Don't run this method on a request that has no such gap; the method would only get in the request's way. If the request only wants something from the reference itself (a passage quoted, a date looked up) and nothing built from it, just do it, say in one line that nothing is being built from the reference, and ignore the rest of this text.

## What it works from

- The reference. Read all of it that you can reach, to the end.
- What is to be built and where it will be used, in the user's words, plus everything else they have said about it.
- The new setting, wherever you can read it: the codebase a port will land in, a house style, the organisation's own documents. Don't ask the user for what you can read there.
- Anything an earlier skill returned in this conversation, labels included: whose each item is and how each fact is known.
- The user's corrections and answers.

## Steps

1. **If something essential is missing, ask for that alone.** No reference named or present in the conversation: ask which reference. A reference but no stated thing to build: ask what is to be built.
2. **Read the whole reference, and the new setting where you can.**
3. **Present your reading, the mismatches and the plan,** as specified under "What it returns".
4. **When the user corrects you, revise and present again.** Update the corrected part and everything that depended on it, in the reading and in the plan. Make the changes the correction forces. Bring the user any change that is theirs to choose. The revised reading and plan need the user's approval just as the first version did.
5. **Stop when the user confirms the reading and plan** as revised after their last correction, or skips confirming. If they skip, the reading remains yours and unconfirmed. If nobody is there to answer, stop after presenting the reading and plan. Build nothing here. The build begins when the user says so, from the reading and plan they confirmed.

## What bears on your judgment

You decide how finely to split the reading, what to ask and how many messages to take. Weigh these, along with this reference.

- **The fate of each part is the user's decision.** The reference suited its author's circumstances. Each part will be kept, adapted because the new setting differs, or dropped, and the deciding facts are about the new setting, which the reference can't show.
- **Break the reading into parts the user can correct.** The user knows why they chose the reference; what they can correct is your reading of it, and only the portion they can see. A summary can only be accepted or rejected as a block. A list of parts, each with its function and its location in the reference, can be fixed exactly where it is wrong. If a clause has two possible meanings and you quietly pick one, or you guess a part's purpose and present the guess as the part's content, you have hidden your reading.
- **Point out mismatches before the user has to.** Wherever the request already departs from the reference, you can see it from those two things alone, and it is the first thing a faithful copy would get wrong. Mentioning it costs you a line. Leaving it for the user to catch costs you their confidence in everything else you read.
- **A rule you write for a gap reads as the user's.** Whatever the reference doesn't say about the new setting is a gap. A rule you write to fill it will look like the user's as soon as it sits next to rules they really gave. Such a rule belongs to the user only if they stated it. The new setting has conventions too; where you can read them, compare the reference against them to see what has to change.
- **Expect misreadings in two places:** parts that look identical but would behave differently in the new setting, and edge cases the reference dispatches in a single clause.
- **A correction spreads.** Parts of a reference lean on each other's assumptions, so fixing your reading of one part affects every part of the reading and plan that relied on the old version, named by the user or not. Changes that follow necessarily are yours to make. So are changes with several possible forms that make no difference to the user in cost or effect; label those as your choice. If the forms do differ for the user, the choice is theirs.
- **Carry over the reference's own checks.** Its tests, checklists or acceptance criteria are the standard the new thing can be measured by. If it has none, say so.

## What it returns

**Your reading of the reference.** Cover everything you could reach and name what you couldn't.

- Start with the reference's overall purpose and the assumptions its parts share, labelled as your reading. A correction to any single part lands here.
- Then list the parts, cut so the user can refer to each by name. For each, give what it does, where it sits in the reference, and what you propose for it in the new thing: keep unchanged; adapt, naming what in the new setting forces the change; or drop, with the reason.
- If a part has more than one possible meaning, list the meanings and say which you used.
- If you guessed a part's purpose, label it "inferred".
- Call out the look-alike parts that would behave differently in the new setting, and the edge cases.

**Every mismatch between the request and the reference,** raised before the user has to raise it, with the other places in the reading it affects.

**A plan for the new thing,** based on the reading. It adopts the reference's own checks, or states that the reference has none.

Every statement in the reading or plan about the new thing or the new setting, including what happens to each part, is one of these kinds. Label it with its kind and handle it as shown:

- **The user said it:** quote them.
- **You read it in the user's own material:** say where. Don't ask them about it.
- **It follows from what the user said:** say what it follows from.
- **You carried it over from the reference, or otherwise propose it:** label it "proposed", say where it comes from, and ask for confirmation.
- **You supplied it:** label it as your assumption. Label general knowledge as such; never present it as something read in the reference.
- **You don't know it:** ask the user, and say what depends on the answer.
- **You asked and the user didn't know or didn't answer:** label it as not known to the user or as unanswered, whichever it was, and don't ask again. The plan states what the build does at that point: take the reversible course, or, if irreversible harm is at stake, hold that part until the user answers.
- **The user deliberately left it open:** it remains theirs to settle; give their reason. Arrange the plan so any answer still fits.
- **An earlier skill found it:** keep the label it came with.
