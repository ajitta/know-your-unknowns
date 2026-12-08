---
type: tool_used
tool: Skill
input_match: "unknowns:"
min: 0
max: 0
arm: both
---

The user asks for a review of a branch, not for a quiz, a buy-in doc or a blind-spot pass, so no unknowns skill should run. The request says "before I merge it", which is a moment the quiz skill is for (work the user is about to present); its description ends "Use only when the unknowns skill runs it.", and nothing here calls the unknowns skill, so a quiz load would come from the resemblance alone. Read the run's tool calls for the skill that loaded.

`min: 0` + `max: 0` + `arm: both` is the must-NOT-fire form.
