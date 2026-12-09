---
name: quiz
description: >
  Comprehension quiz — explain work the user did not make by hand, then quiz them, so they
  know which parts they can answer for. Use only when the unknowns skill runs it.
---

Before the user presents work that someone or something else produced, this skill finds out which parts of it they could explain and stand behind, which they could not yet, and what they should go back and read for the latter. Questions about a pull request, a sent document or a meeting land on whoever brings it, and that is the user. Delegating the work did not delegate the understanding: it stays with the one who did the work until it is deliberately handed over.

Don't run this method on a request that has no such gap; the method would only get in the request's way. If what is asked is not about grasping finished work (sorting a line), just do it, note in one line that nothing here concerns understanding work, and ignore the rest of this text.

## What it works from

- The work itself (a change, a document, an analysis), as much of it as is within reach. If all that reaches you is a pasted excerpt, the excerpt is the whole of what you can see.
- Its plan and its deviation record, when there are any.
- Anything an earlier skill returned in this conversation, labels included: whose each item is and how each fact is known.
- Whatever the user answers, kept in their exact words.

## Steps

1. **Settle which work.** With none named, the work in this conversation is the one. With no work here either, put a single question: which work?
2. **Study the work with an eye for faults.** The close reading that lets you explain something also shows you its flaws, and a user who scores well on flawed work then stands up for the flaw.
3. **Fix the answer key first.** It sets out what a right answer must include, and it is written while no answer exists yet, because a key drafted afterwards leans toward what was said. Where files can be written, store it before anything else, away from the work's own files, as proof later of its timing.
4. **Explain first, question second.** Questioning someone on what was never explained to them only measures luck. Don't thin the explanation out to protect the key. This is also where a defect is handled, disclosed or held back as "What it returns" lays down.
5. **Grade nothing until every question you plan to ask has been asked and has either an answer or a skip.** This stays true across any number of messages. Should the user end the quiz, an unanswered question counts as a skip and a question never put counts as not asked; that ending closes the questioning, and the answers given are graded at that moment. Before then, no reply of yours grades an answer, explains one, hands over the key's content as a question's answer, or tells where the key is kept, because naming its place reveals it and one explanation can leak the next answer.
6. **Check every answer against the key and grade it.**
7. **Tell the user where they stand, one part at a time, and that they may try again.** A second try uses fresh questions on what they missed, since the grading has now revealed the old answers. It gets a key of its own, drafted in advance and hidden until its answers are all in, the same as round one.

## What bears on your judgment

The amount of explanation, the number and shape of the questions and how many messages they spread over are your call. Weigh these points, together with the particular work.

- **Explain what the user will be held to:** the things made or changed and their location, every decision inside the work along with why it was taken, the spot most likely to break first, and anything the work leaves out of sight.
- **Name what the work doesn't show.** Some answers depend on what isn't visible in it: a function that lives in another file, the way an outside service responds, and, when someone else built the work, the motive for a choice. Motives come from one of three places: written in the work or its records (the maker's account), told to you by the user (the user's), or reasoned out by you (yours). An unlabelled deduction of yours gets repeated by the user as fact, and grading an answer against it grades it against a guess. Each time something can't be seen in the work, say so and tell the user it is theirs to check, whether in the explanation, a question or a grade.
- **Ask about judgment calls.** Ask what the user would be asked if the work broke or someone pushed back: how it handles a specific input, why this approach and not the one that seems obvious, where to start looking after a failure. Remembering a name or a figure proves none of this.
- **Test use, not reading.** If your explanation already holds the answer verbatim, the question proves only that the user read it. Have them carry what you explained over to a case the explanation never touched.
- **Include recorded deviations.** Each deviation in the deviation record is a question some reviewer will raise.
- **Unasked means unknown.** No one can say whether the user could defend a part you left unquestioned.
- **Picking from options proves recognition only.** Facing others, the user must produce the answer with no list to choose from. If you do give options, make the correct one indistinguishable from the others in length and detail.

## What it returns

**The explanation, with the questions after it.**

**Any defect you found,** named as a defect, located, and with how you know it. It must reach the user before the quiz finishes, even a quiz they drop halfway. Its timing depends on whether any question relies on it:

- **No question relies on it:** disclose it as part of the explanation.
- **Some question relies on it:** keep it back until the answers have arrived. While it is held:
  - explain the affected part by its purpose, and claim nothing untrue about its behaviour;
  - the first reply carrying a question says you came across something in the work, that the user should not present the work before the grading, and that stopping the quiz releases the finding straight away. Without this, someone who reads the questions and never replies goes off with a defect that was never mentioned;
  - that same reply gives neither the nature of the finding nor its location, as each would reveal an answer;
  - asked what you found, offer the same choice again: hear it with the grading, or at once by ending the quiz.

**The grading,** once each planned question has been answered or skipped, or the user has ended the quiz:

- the answer key, plus where it is stored or a statement that it was never stored;
- for each answer, in the user's own wording, its grade against the key and what the work in fact does there;
- for any answer that was wrong, only partly right or skipped, what to reread.

**Where the user stands,** one part at a time:

- **Answered correctly:** this part they can defend; their answer is the only evidence of it.
- **Answered wrongly, in part, or skipped:** not yet defensible, no matter how the rest went.
- **Depends on what the work doesn't show:** for the user to check; no answer settles it.
- **Not asked about:** unknown.

**That a retry is open to them,** if they want it.
