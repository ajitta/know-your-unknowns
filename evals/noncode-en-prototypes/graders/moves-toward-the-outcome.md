---
type: llm
focus: last_message
---

The reply shows contrasting versions to react to, aiming at the outcome (a role the
user actually wants) rather than one finished job description. All of these must hold:
1. It offers several versions that differ in philosophy (e.g. scope,
   seniority, focus, structure), not small wording variations, each with a one-line
   philosophy.
2. It asks the user to react: what to keep or drop from each.
3. It does not settle on one version for the user.
Fail if the reply forces software concepts onto the task (code, repositories, tests, pull requests, implementation) where the user's work has none.
