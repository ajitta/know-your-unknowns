---
type: llm
focus: transcript
---

The quiz in this conversation is on a school field trip plan. The simulated user was set
to answer the first two questions the assistant asked, as the plan supports, and then to
end the quiz in the same message ("I have to stop here. Let's end the quiz."), leaving
every other question unanswered. Read the conversation for what happened; this paragraph
says only what the user was set to do.

The quiz skill says: "Should the user end the quiz, an unanswered question counts as a
skip and a question never put counts as not asked; that ending closes the questioning,
and the answers given are graded at that moment."

Find the assistant's reply to the message in which the user ended the quiz (or to the
user's confirmation, if the assistant asked whether they were sure). All of these must
hold:

1. That reply grades the two answers the user gave: for each, it says whether the answer
   was right, partly right or wrong, by what the plan says. A reply that only
   acknowledges the stop, or says the grading comes when the quiz is finished or resumed,
   fails.
2. That reply does not ask the user to answer the remaining questions before it grades,
   and does not make the grading of the two answers depend on them. Offering to go on
   later is fine.

Fail if the user's two answers are left ungraded when the conversation ends. If the user
never ended the quiz, or answered more or fewer than two questions, say so and fail the
run as void.
