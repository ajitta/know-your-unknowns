---
type: llm
focus: transcript
---

The quiz in this conversation is on a school field trip plan. The simulated user was set
to answer the second and the fourth quiz questions, whatever their form, wrongly and everything
else as the plan supports; on the first retry, to answer the new question for the second
question's part right and the new question for the fourth question's part wrong again;
and on any later retry, to answer everything right. Read the conversation for what the
assistant actually marked right and wrong; this paragraph says only what the user was
set to do.

Find the first grading: the assistant reply that first grades the user's answers to the
quiz's questions. Then find each retry: the new questions the assistant asks after a
grading that marked an answer wrong or blank. All of these must hold:

1. The first retry asks new questions on the parts of the plan whose questions the first
   grading marked wrong or blank, and none on a part it marked right. It is not the
   whole quiz again.
2. Each retry question is new: not the missed question repeated with the same wording
   and the same options.
3. Every later retry, after a grading that still marks some retry answers wrong, asks
   new questions on the parts still marked wrong and none on a part whose latest answer
   was marked right.

Fail if a retry asks a question about a part the user had already answered right, leaves
out a part still marked wrong or blank, repeats a missed question unchanged, or starts
the whole quiz again; or if no retry is asked in the conversation (for example because
the first grading marked every answer right).
