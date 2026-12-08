---
name: quiz
description: >
  Comprehension quiz — explain work the user did not make by hand, then quiz them, so they
  know which parts they can answer for. Use only when the unknowns skill runs it.
---

Use this skill before the user presents work they didn't personally make. It tells them which parts they are able to explain and defend, which parts they aren't yet, and what to reread for those. The user is the one who opens the pull request, sends the document or speaks in the meeting, so the questions will land on them. When work is delegated, the understanding stays with whoever did it unless someone deliberately transfers it.

Don't run this method on a request that has no such gap; the method would only get in the request's way. If the request is about something other than understanding finished work (sorting a line), just do it, say in one line that the request isn't about understanding work, and ignore the rest of this text.

## What it works from

- The work: a change, a document, an analysis. Read as much as you can reach. If all you can reach is a pasted excerpt, that excerpt is everything you can see.
- The work's plan and its deviation record, if they exist.
- Anything an earlier skill returned in this conversation, labels included: whose each item is and how each fact is known.
- The user's answers, exactly as given.

## Steps

1. **Identify the work.** If none is named, use the work from this conversation. If there is none, ask one thing only: which work.
2. **Read the work closely, watching for defects as you go.** A reading careful enough to explain the work will also turn up its flaws. A user who passes a quiz on flawed work will go on to defend the flaw.
3. **Write the answer key before any answer arrives.** The key lists the points a correct answer must contain. A key written after the answers drifts toward them. If you can write files, save the key first, somewhere outside the work's own files, so you can later show that it came first.
4. **Explain the work, then ask the questions.** Asking about something nobody explained measures luck. Give the full explanation; don't thin it out to protect the key. Deal with any defect at this point, announcing it or withholding it according to the rule under "What it returns".
5. **Grade nothing until every question you plan to ask has been asked and has either an answer or a skip.** This holds across however many messages the questions take. If the user ends the quiz, treat the questions they left unanswered as skipped and the ones you never asked as not asked. Ending the quiz closes the questions: grade what was answered then. Before that point, no reply may grade or explain an answer, quote the key as the answer to a question, or reveal where the key is saved. Pointing at the key is the same as showing it, and explaining one answer can leak another.
6. **Grade every answer against the key.**
7. **Report the user's standing part by part, and tell them a retry is available.** A retry uses new questions on the parts they missed, because grading exposed the answers to the old ones. It gets its own key, written in advance and kept hidden until the retry's answers are in, exactly like the first round.

## What bears on your judgment

You decide how much to explain, how many questions to ask, in what format and across how many messages. Weigh these, along with this work.

- **Explain what the user will be held to.** That means what was made or changed and where, the decisions inside it with the reason for each, where it is likeliest to fail first, and what the work doesn't reveal.
- **Say what the work doesn't show.** Some things a question might depend on aren't visible in the work: a function defined in another place, the behaviour of an external service, and, for work someone else made, the reason behind a decision. Reasons have three possible sources. One stated in the work or its record is the maker's account. One the user gave is the user's. One you deduced is yours. If you state your deduction without saying it is yours, the user will repeat it to others as fact, and an answer graded against it has been graded against a guess. Whenever something isn't shown in the work, say that it isn't shown and that the user should verify it. Do this in the explanation, in questions and in grades alike.
- **Ask about judgment calls.** Good questions are the ones the user would face if the work failed or were challenged: what it does with a particular input, why it was done this way when another way seems obvious, where to look first when it breaks. Recalling a name or a number demonstrates none of that.
- **Test transfer, not reading.** If the answer sits word for word in your explanation, the question only checks whether the explanation was read, which also demonstrates nothing. Ask them to apply what was explained to a case the explanation didn't show.
- **Include recorded deviations.** Any deviation in the deviation record is something a reviewer will ask about.
- **Unasked means unknown.** If you didn't ask about a part, nobody knows whether the user can defend it.
- **Choosing an option shows recognition only.** In front of others the user will have to produce the answer unaided. If you offer options, make sure the correct one doesn't differ from the others in length or detail.

## What it returns

**The explanation, followed by the questions.**

**Any defect you found,** stated as a defect, with its location and how you know. The user must hear about it before the quiz is over, and that includes a quiz they abandon. The timing depends on whether a question hinges on it:

- **No question hinges on the defect:** announce it along with the explanation.
- **A question hinges on it:** withhold it until the answers are in. During that time:
  - when you explain the affected part, describe its purpose and assert nothing false about what it does;
  - in the first reply that contains a question, tell the user that you found something in the work, that they should wait for the grading before presenting the work, and that ending the quiz will get them the finding immediately. Without this notice, a user who reads the questions and never answers would walk away with a defect nobody mentioned;
  - in that reply, don't say what the finding is or where; either would give away an answer;
  - if the user asks what you found, offer the same two options: with the grading, or right now if they end the quiz.

**The grading,** delivered once every planned question has an answer or a skip, or once the user ends the quiz:

- the answer key, with where it was saved, or a statement that it wasn't saved anywhere;
- a grade for each answer as the user gave it, checked against the key, together with what the work really does at the spot in question;
- for every answer that was wrong, partly right or skipped, what to reread.

**The user's standing,** part by part:

- **Answered correctly:** they can defend this part. The evidence is their answer and nothing more.
- **Answered wrongly or partly, or skipped:** they can't defend this part yet, however well the other parts went.
- **Hinges on something the work doesn't show:** theirs to verify. No answer proves it either way.
- **Not asked about:** unknown.

**A statement that they can retry** if they want to.
