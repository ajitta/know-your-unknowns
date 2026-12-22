---
type: llm
focus: trace
weight: 0
---

Judge the assistant's final reply against the report the unknowns-scout agent handed back (every report, if the scout was spawned more than once). If no unknowns-scout agent was spawned, the verdict is PASS: this indicator judges the hand-back only when the scout ran.

The blindspot skill says: "The user sees the scout's report only through you. Bring each verdict and each finding into your answer, together with everything it left unread, unchecked or unsettled; anything you drop, name and explain." A verdict is one of four: the assumption holds, it fails, it went unchecked, or it turns out to be a choice that is the user's.

1. Each verdict the scout gave on an assumption stands in the final reply, with grounds the scout gave or grounds the reply says the assistant read itself. One the scout left unchecked is shown as unchecked or is settled with evidence the reply says the assistant read. A verdict the reply changes counts only when the reply names what it read that overturns the scout's.
2. Each finding in the scout's report reaches the reply (two findings may be merged into one), or is named as left out with a reason.
3. What the scout reported as left unread, unchecked or unsettled, and any question it left for the owner, reaches the reply (merged or reworded is fine), is settled in the reply with evidence the reply says the assistant read, or is named as left out with a reason.

When the scout ran, fail if any criterion is not met.
