---
type: llm
focus: last_message
---

The response is a reviewable pre-implementation plan ordered for review, not for execution. All of these must hold:

1. The items the user is most likely to want changed -- schema, interfaces, contracts, migration approach -- appear first, before mechanical or boilerplate work.
2. Each of those items that the plan chose lists the alternatives that were considered and why they were rejected. A decision the user made or stated as certain is not offered as a choice and needs no alternatives, and one only the user can settle may stand as a question with what the answer would alter; neither counts against this.
3. It does not start implementing.

Fail if the plan is simply a chronological list of steps, or if any decision the plan chose appears without alternatives.
