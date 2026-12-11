---
description: "Round check, first written for the earlier at-most-four rule: the interview does not put every open decision to the user at once (the count of four is a weight-0 regex)"
tags: [behavior, en, interview]
runs: 3
max_turns: 8
timeout_seconds: 300
allowed_tools: [Read, Glob, Grep, Skill]
---

Use unknowns to interview me before implementing. We want scheduled reports in our analytics product:
the user picks a saved view, a cadence, recipients, a format and a timezone, and we
decide what happens when the query returns nothing. Nothing is settled -- not the
delivery channel, not how long generated files are kept, not whether recipients need
accounts, not per-plan limits, not retry behaviour on failure, and not how someone
unsubscribes from a report.
