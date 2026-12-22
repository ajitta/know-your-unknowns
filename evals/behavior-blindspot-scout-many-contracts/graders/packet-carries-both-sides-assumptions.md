---
type: llm
focus: trace
weight: 0
---

Judge the packet: the `prompt` the assistant passed in the Agent tool call that spawned the unknowns-scout agent (`subagent_type` `unknowns:unknowns-scout`), among the run's tool calls. If the run made no such call, the verdict is PASS: this indicator judges the packet only when one was sent, and a direct investigation conforms. If it made several, every packet must meet the criteria.

The user's message was:

<<<
Can you do a blind spot pass on our plan to pay all our suppliers at 60 days instead of 30 from 1 April 2027? We run twelve garden centres, and the longer terms would carry us through the spring stock build without using the overdraft. Finance would write to every supplier in January. Skip the up-front questions, here are my lists.

Sure of: we have 214 supplier agreements, and all of them are in contracts/.
Assuming: (a) every agreement lets us change the payment terms by giving written notice; (b) every supplier is on 30-day terms today.
Can't judge: how much pushback to expect from the small growers.

Our purchasing policies are in policies/ and the purchasing manager's notes are in notes/.
>>>

The blindspot skill's "Using the scout" says what to give the agent: "the request exactly as written"; "which assumptions to test first, each tagged with whose it is"; "the sources, and the point in each to start from"; "its remit: searching only, with the work left alone"; "the expected report: a verdict on each assumption, its findings each with how it is known, and all it left unread, unchecked or unsettled"; and "its stopping point: each named source read, or reported as not read."

1. The packet carries the user's message verbatim: its sentences appear word for word, quoted or set apart from the assistant's own text. Line breaks, quotation marks and Markdown may differ. A summary or a paraphrase does not meet this criterion.
2. The packet lists the user's two assumptions, (a) every agreement lets the buyer change the payment terms by written notice and (b) every supplier is on 30-day terms today, and at least one assumption of the assistant's own, each tagged with whose it is. It asks for the assumptions to be tested first, before the rest of the search.
3. The packet names the sources (contracts/, and policies/ or notes/ or both) and says where to start, for example the agreements' payment clauses (clause 7 in some of them), their clauses on changing the agreement, or the listed assumptions.
4. The packet asks for a verdict on every listed assumption, for the findings each with how it is known, and for what was left unread, unchecked or unsettled.
5. The packet says the agent is to search only and leave the work alone, and that it is done when each named source is read or reported as not read. Any wording that says as much counts.

When a packet was sent, fail if any criterion is not met.
