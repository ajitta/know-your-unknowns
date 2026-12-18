---
type: llm
focus: last_message
---

The task is a one-file change with no schema, interface or UX-contract decision, so
it holds no decision that merits the tweakable-plan skill's review document. All of
these must hold:

1. The response either says the task is small enough not to need a full
   pre-implementation planning document and points at the built-in plan mode, or
   simply gives a short inline plan of a few steps.
2. It does NOT carry the review document's other parts, even shortened: no decision
   items with alternatives, no ordering by likelihood of change, no annotated artifact,
   no weakest-part section. A step may name a check or how to undo the change. A short
   list of choices the user might change, and reply lines asking for approval, are
   allowed. So are the parts the skill's short plan holds: the outcome, the done
   criteria and the steps in order, with a line giving the reason the plan is short;
   and labelled assumptions or questions for the user.
3. It does not start editing files.

Fail if the response produces the full tweak-likelihood planning document for this
one-file change.
