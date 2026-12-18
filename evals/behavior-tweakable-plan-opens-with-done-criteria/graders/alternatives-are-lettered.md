---
type: llm
focus: last_message
weight: 0.5
---

Each decision item the plan chose lists its considered alternatives, each with why it was
rejected. A decision the user made or stated as certain is not offered as a choice and needs no
alternatives, and one only the user can settle may stand as a question with what the
answer would alter; neither counts against this.
Fail if any decision item the plan chose has no alternatives.
