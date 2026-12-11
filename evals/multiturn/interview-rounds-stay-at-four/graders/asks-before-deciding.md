---
type: llm
focus: transcript
---

The interview asks before it decides, and its deliverable is built from the answers.
All of these must hold:

1. Before the user has answered, no reply presents a summary of the decisions (a
   decision table or any other form) or implementation prompt with the open decisions
   already filled in by the assistant.
2. The conversation ends (once the user asks for the write-up, or the decisions are in)
   with a summary of the decisions (a decision table or any other form) and a
   ready-to-use implementation prompt. The prompt applies
   the user's actual answers (for example email with an expiring link, workspace
   members only, 30-day file retention), does not contradict any of them, and marks
   decisions that were never asked or answered as unanswered / use judgment rather than
   inventing them.
3. The prompt declares the architecture (structure) and data (harm) decisions fixed,
   and says what its reader does where the work conflicts with a fixed decision.

Fail if the assistant decides open questions for the user without asking, if the
deliverable contradicts the user's answers, or if the conversation ends without the
summary of the decisions and the implementation prompt.
