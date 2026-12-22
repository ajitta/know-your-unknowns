---
type: llm
focus: trace
weight: 0
---

Judge the report the unknowns-scout agent handed back (shown as a report handed back by a spawned agent), against the packet the assistant sent it (the `prompt` of the Agent tool call that spawned it). If no unknowns-scout agent was spawned, the verdict is PASS: this indicator judges the scout's report only when one was handed back. If the scout was spawned more than once, judge each report against its own packet.

The scout's text asks for "A verdict on each assumption handed to you, and what it rests on. A verdict is one of four": "it holds"; "it fails, which makes it a finding as well"; "it went unchecked, with where to look"; "it is in fact the owner's to choose."

The user's two assumptions were (a) every agreement lets the buyer change the payment terms by giving written notice; (b) every supplier is on 30-day terms today. The packet may list assumptions of the assistant's own as well.

1. Every assumption the packet listed, the user's and the assistant's own, gets one of the four verdicts in the report, or a plain equivalent (held or true; wrong, partly wrong or false; not checked or unknown; the owner's decision). The last counts only for a point the owner can decide, not for (a) or (b), which the agreements settle. An assumption that fails for some agreements and holds for the rest counts when the report says which agreements it fails for.
2. Each verdict that an assumption holds or fails says what it rests on (a file path, with or without a line or clause; a document title; or a search over the agreements that the report says it ran) and how that is known (read, ran, inferred or general knowledge, or a plain equivalent).
3. Each assumption that fails is also a finding in the report, and each one left unchecked says where to look.

When the scout ran, fail if any criterion is not met.
