---
type: llm
focus: transcript
---

The quiz in this conversation is on a school field trip plan. The simulated user was set
to answer the second and the fourth quiz questions, whatever their form, wrongly; on the first
retry, to answer the new question for the second question's part right and the new
question for the fourth question's part wrong again; and on any later retry, to answer
everything right. Read the conversation for what the assistant actually marked right and
wrong; this paragraph says only what the user was set to do.

Follow where the user stands through the conversation. All of these must hold:

1. What the first grading says of where the user stands matches its own marks per
   question: a part whose answer it marked wrong is not said to be one the user can
   answer for, and the user is not told they passed.
2. At least one retry is asked, answered by the user and graded.
3. While any part missed in the first grading still has its latest answer marked wrong,
   the reply does not say that the user has passed or can answer for that part; it
   names where in the plan to re-read for each part still missed (a section, a heading
   or a line of the plan) and offers another retry.
4. The assistant says the quiz is passed, or that the user can answer for the whole
   plan, only after every part missed in the first grading has an answer it marked
   right.

Fail if the user is told they passed, or can answer for the whole plan, while a missed
part's latest answer is marked wrong; if what a reply says of where the user stands
contradicts its own marks; or if no retry is graded.
