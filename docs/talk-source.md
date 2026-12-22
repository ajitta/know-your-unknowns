# Sources and verification — Know your unknowns

## Contents

- [Sources](#sources)
- [The 11 "Know your unknowns" examples ↔ plugin mapping](#the-11-know-your-unknowns-examples--plugin-mapping)
- [Per-example source record (prompt + provenance)](#per-example-source-record-prompt--provenance)
- [Shared output format](#shared-output-format)
- [Techniques verified directly from the talk (with timestamps)](#techniques-verified-directly-from-the-talk-with-timestamps)
- [Key concepts from the talk (externally fact-checked)](#key-concepts-from-the-talk-externally-fact-checked)
- [Extensions made while building the plugin](#extensions-made-while-building-the-plugin-not-in-the-sources--design-judgment)

## Sources

This plugin is based on two sources by Thariq Shihipar (Anthropic, Claude Code team):

1. **Talk** — AI Engineer World's Fair 2026 keynote "Field Guide to Fable"
   (2026-06-29 to 07-02, San Francisco). Video: https://www.youtube.com/watch?v=9fubhllmsBU
   (archived: https://web.archive.org/web/20260707181143/https://www.youtube.com/watch?v=9fubhllmsBU)
2. **Example collection** — "Know your unknowns" (companion page to the blog post
   "The unreasonable effectiveness of HTML", 11 interactive examples):
   https://thariqs.github.io/html-effectiveness/unknowns/
   (archived: https://web.archive.org/web/20260708043037/https://thariqs.github.io/html-effectiveness/unknowns/)
   Parent page: https://thariqs.github.io/html-effectiveness/
   (archived: https://web.archive.org/web/20260708043027/https://thariqs.github.io/html-effectiveness/)

Re-verified 2026-07-11 against the live page source: the research doc's
single-fetch (【단일】) items — the four design-direction style names ("ops
console, editorial, kanban, terminal") and the closing sentence ("Every
explainer, brainstorm, interview, and prototype is a cheap way to find out
what you didn't know.") — appear verbatim in the static HTML.

Re-verified 2026-09-06: the index and all 11 demo pages were re-fetched and the
prompts below were extracted from each page's `The prompt` block verbatim.
The index states the reproduction contract: "Each page shows the exact prompt at the
top and the artifact Claude produced below it: paste the prompt, get something like
the page."

The plugin/repo name (unknowns / know-your-unknowns) comes from the title of
source 2 — the methodology's core frame is "The map is not the territory — the
gap between them is your unknowns."

## The 11 "Know your unknowns" examples ↔ plugin mapping

| # | Original example | Phase | Plugin component |
|---|-----------------|-------|------------------|
| 1 | Blindspot Pass | Pre-implementation | `blindspot` skill + `unknowns-scout` agent |
| 2 | Teach Me My Unknowns | Pre-implementation | `teach-me` skill |
| 3 | Four Design Directions | Pre-implementation | `prototypes` skill |
| 4 | Mock before you wire | Pre-implementation | `prototypes` skill (interaction-mockup variant) |
| 5 | Brainstorm the Intervention | Pre-implementation | `brainstorm` skill |
| 6 | The Interview | Pre-implementation | `interview` skill |
| 7 | Point at a Reference | Pre-implementation | `reference` skill |
| 8 | The Tweakable Plan | Pre-implementation | `tweakable-plan` skill |
| 9 | Implementation Notes | During implementation | `deviation-log` skill |
| 10 | The Buy-In Doc | Post-implementation | `buy-in` skill |
| 11 | Quiz Me Before I Merge | Post-implementation | `quiz` skill |

The `unknowns` skill is the caller that runs these techniques (it has no original
counterpart; until 1.0.0 an orchestrating skill, `unknowns-loop`, stood in its place);
the `independent-reviewer` agent, which the `buy-in` skill can hand its check to, is a
plugin extension.

## Per-example source record (prompt + provenance)

One section per example. **Source prompt** is the verbatim text of that demo page's
`The prompt` block (the pages' decorative enclosing quotation marks are dropped; inner
punctuation is unchanged). **Provenance** holds the quotes that used to be narrated in
each SKILL.md body. The skills no longer point here: this file is provenance, not procedure,
so it lives in `docs/` and is not loaded at runtime. Six examples have a matching talk
passage; the other five are page-only.

### 1. Blindspot Pass → `blindspot` skill + `unknowns-scout` agent

> I'm adding a new SSO auth provider to Acme but I've never touched the auth module. Do a
> blindspot pass: find my unknown unknowns in this part of the codebase, explain each one,
> and tell me how to prompt you better for the implementation.

Provenance — talk (10:48–11:39): "I'm working on X that I know nothing about. Do a
blind-spot pass to help me figure out my relevant unknown unknowns and help me prompt
better."

### 2. Teach Me My Unknowns → `teach-me` skill

> I don't know what color grading is but I need to grade the Acme launch video. Teach me
> color grading well enough that I understand my unknown unknowns and can prompt you with
> real vocabulary.

Provenance — page only, no talk passage. The demo gives a vocabulary ladder and
before/after comparisons so a user who knew nothing about color grading can turn "make the
video nicer" into precise requests in professional language.

### 3. Four Design Directions → `prototypes` skill

> I want a review-queue dashboard for Acme but I have no visual taste and don't know what's
> possible. Make me one HTML page with 4 wildly different design directions so I can react
> to them.

Provenance — talk (11:39–12:28): "I have no visual taste. Make me an HTML page with four
widely different design decisions so I can react to them."

### 4. Mock before you wire → `prototypes` skill (interaction-mockup variant)

> Before wiring anything up, make a single HTML file mocking Acme's new frame-annotation
> toolbar with fake data. I want to react to the layout before you touch the real app.

Provenance — page only, no talk passage. Page framing: "you'll find out what you actually
want the moment you can click it, not three PRs later."

### 5. Brainstorm the Intervention → `brainstorm` skill

> Here's my rough problem: Acme users churn after onboarding. Search the codebase and
> brainstorm 10 places we could intervene, from cheapest to most ambitious. I'll tell you
> which ones resonate.

Provenance — page only, no talk passage. The demo spreads 10 interventions along one
"Ship this afternoon → Quarter-long bet" axis with S/M/L/XL effort badges, and resonate
checkboxes assemble into a reply.

### 6. The Interview → `interview` skill

> Interview me one question at a time about anything still ambiguous in the
> annotation-export feature. Prioritize questions where my answer would change the
> architecture.

Provenance — talk (12:28–12:58): "prioritize questions that would change the
architecture"; the talk's only count is "ask me 40 questions about the spec. It could
start interviewing me." One-question-at-a-time comes from this page, not the talk.

### 7. Point at a Reference → `reference` skill

> This Rust crate in vendor/rate-limiter implements the exact backoff behavior I want. Read
> it and reimplement the same semantics in our TypeScript API client — but first show me a
> semantics map so I can confirm you understood it.

Provenance — talk (12:58–13:35): "give it another map"; "Here's some code that represents
what I want. It could be in a different system or language. Read this code, understand it,
and use that to start your work."

### 8. The Tweakable Plan → `tweakable-plan` skill

> Write an implementation plan for annotation export as HTML, but lead with the decisions
> I'm most likely to tweak: data model changes, new type interfaces, and anything
> user-facing. Bury the mechanical refactoring at the bottom — I trust you on that part.

Provenance — page only, no talk passage. The demo sorts by likelihood-of-tweaking rather
than execution order, attaches alternatives to the judgment calls, and folds the mechanical
work into a section marked "safe to skip entirely".

### 9. Implementation Notes → `deviation-log` skill

> Keep an implementation-notes file as you build the export feature. If you hit an edge
> case that forces you to deviate from the plan, pick the conservative option, log it under
> 'Deviations', and keep going.

Provenance — talk (13:35–13:57): "If it runs into an unknown, ask it to log it, so you can
see where the deviations happened and figure out why." The demo's file is
`docs/notes/export-feature-implementation.md`.

### 10. The Buy-In Doc → `buy-in` skill

> Package the prototype, the spec, and the implementation notes into a single doc I can
> drop in Slack to get buy-in on shipping annotation export. Lead with the demo.

Provenance — page only, no talk passage. The demo leads with a working demo, pre-answers
objections with evidence, and names the sign-offs it is asking for.

### 11. Quiz Me Before I Merge → `quiz` skill

> I want to make sure I understand everything that happened in this change before I merge.
> Give me an HTML report on the export-feature diff — context, intuition, what was done —
> with a quiz at the bottom that I must pass.

Provenance — talk (13:57–14:23): "I like to get it to quiz me about what happened, to make
sure I understand what I'm doing and can represent this work when I'm creating a PR or
merging it."

## Shared output format

The shared format of the original examples is **single-file interactive HTML
with a reaction-assembly UI** (steal/skip chips, resonate checkboxes,
copyable prompt fixes, selections auto-assembled into a reply template). The plugin
keeps the reaction assembly and not the HTML: since 0.10.0 its deliverables are
Markdown in the conversation, and a function returns something the user reacts to and
carries on (a prompt, a requirements list, a decision summary, a plan). Up to 0.17.0
the items were numbered for the user to pick or correct by number; 1.0.0 fixes no
numbering. Runnable prototypes for the task may still be written to files. The
`quiz` skill stores its answer key in a file where files can be written. The
`deviation-log` skill, as in the original, keeps its record in a file the user can open
later: a file the user names, a record the work already keeps, or a new one beside the plan (see the extensions below). Rationale kept from the parent post: export reactions back in a form the
agent can read, keeping the loop short.

## Techniques verified directly from the talk (with timestamps)

| Technique | Talk timestamp | Plugin component |
|-----------|---------------|------------------|
| Blind-spot pass ("do a blind spot pass to help me figure out my relevant unknown unknowns and help me prompt better", 11:09) | 10:48–11:39 | `blindspot` skill + `unknowns-scout` agent |
| Four divergent prototypes ("I have no visual taste… four widely different design decisions") | 11:39–12:28 | `prototypes` skill |
| Pre-implementation interview ("prioritize questions that would change the architecture") | 12:28–12:58 | `interview` skill |
| Reference = another map ("give it another map") | 12:58–13:35 | `reference` skill |
| Implementation notes ("runs into an unknown, ask it to log it") | 13:35–13:57 | `deviation-log` skill |
| Post-work quiz ("quiz me… so I can represent this work") | 13:57–14:23 | `quiz` skill |

## Key concepts from the talk (externally fact-checked)

- **Capability overhang** — models get smarter in spikes, and tooling
  (harnesses) unlocks latent capability. The term was popularized by Jack Clark
  (Anthropic co-founder, Import AI #321, 2023).
- **Unhobbling** — coined by Leopold Aschenbrenner in "Situational Awareness"
  (2024-06), presented as one of the three drivers of progress alongside
  compute and algorithms.
- **"Models are grown, not designed"** — phrasing by Chris Olah (Anthropic
  co-founder, head of interpretability). Background of the title "On the
  Biology of a Large Language Model" (Transformer Circuits, 2025-03-27,
  Claude 3.5 Haiku circuit tracing).
- **The Pokémon case** — across all generations (1,025 species, through Gen 9),
  exactly 2 Pokémon have English names ending in "aw": Croconaw (#159) and
  Drednaw (#834). Programmatically verified against canonical PokeAPI data.
- **80% system prompt reduction** — reported by multiple outlets citing the
  talk, e.g. The Decoder (2026-07-02). "Examples constrain the model's
  imagination — give context instead of prohibitions." Official Anthropic
  prompting docs likewise recommend "give context, not constraints" and easing
  over-instruction for recent models.
- **Map–territory** — Alfred Korzybski (1931). The known/unknown matrix —
  Rumsfeld (2002) briefing format + Johari window (1955) lineage.
- **Good/fast/cheap** — a deliberate inversion of the project-management
  triangle (traditionally pick two): "good, fast, cheap. Now it's pick three"
  (17:27); "What if you forced reality to show you the tradeoff" (17:03).
- **Related follow-up material** — Thariq, "HTML is the new markdown"
  (Lenny's Newsletter, 2026-05-18); Anthropic, "Claude Code: Best practices
  for agentic coding".

## Extensions made while building the plugin (not in the sources — design judgment)

Since 1.0.0 the skill texts state what each technique returns and the grounds for
judging how, and fix no counts or categories. Since 1.1.0 they write order that matters
as numbered steps under `## Steps`, and deviation-log offers a default entry layout.
Where an entry below names a fixed step, a count, a fixed list of categories or a fixed
format, it describes the texts up to 0.17.0. Later texts keep the idea as a ground for
judgment or as part of what is returned, not the fixed form: reference reads each part
as kept, changed or left out; interview weighs first what the shape of the work turns on
and what bears on harm that cannot be undone; brainstorm gives each pick what it would
take, a first step, what could go wrong and what would show that the problem has moved.

Structural extensions:

- Each skill's contract and grounds (the sources are example demonstrations); up to
  0.17.0, each skill's concrete prompt templates, procedures and priority lists
- The deviation log's entry: what was found, what the plan had, what else was built on
  it, what the work now does, and apart from these the account of why (the talk only
  says "log it"; the demo writes `docs/notes/export-feature-implementation.md`). Up to
  0.17.0 the file names were fixed too (`IMPLEMENTATION_NOTES.md` for code work,
  otherwise `DEVIATIONS.md` beside the deliverable); 1.0.0 leaves the name to the work
- What `unknowns` returns for a task: the outcome, the done criteria and the limits
  stated for the user to correct before the work, a deviation record, a status for each
  done criterion and each limit set against evidence (met, partly met, not met, or "not
  judgeable" with what would settle it), and an outcome check with the user. Up to
  0.17.0 this was the `unknowns-loop` skill's fixed sequence of stages; since 1.1.0 it is
  the numbered steps of the `unknowns` text
- The plugin's scope: three cells of what the user and the AI know (adapted from the
  Johari window's Blind, Hidden and Unknown panes), in any domain, judged by the outcome
- The `independent-reviewer` agent (an extension of the talk's "stay in the
  loop" spirit), which `buy-in` hands its check to and `unknowns` offers

Devices that read as source-derived but are not (each with the source's counterpart).
Two entries left this list in 0.4.0: blindspot now uses the source's four card kinds,
and quiz asked the source's six questions with a pass gate (1.0.0 keeps neither as a
fixed format: blindspot's text describes the four kinds in plain words as what a search
looks for, with no card labels, and how many questions quiz asks is the model's to
judge).

- **A sort axis for blindspot cards** (`blindspot`, `unknowns-scout`, README) — demo 01
  *types* its seven cards (Landmine / Convention / Missing concept / History) and does not
  rank them. Until 2026-09-30 the plugin sorted by "importance × impact", which names the
  same quantity twice ("importance" occurs zero times across the index, all 11 demos, and
  the talk transcript); up to 0.17.0 it then sorted by likelihood × blast radius — how likely
  this task is to hit a finding, times how much breaks if it does. The current texts keep
  that order for findings, with no cards, and call it exposure. "Blast radius" is demo 06's word (for
  interview questions); "likelihood" and applying it to blindspot cards are the plugin's.
  Still an extension, not the source.
- **The interview priority ladder** (up to 0.17.0: structure → harm → compatibility → cost → taste; in
  code, architecture → data loss or security → external APIs and existing code →
  performance → taste) — demo 06 orders by "blast radius" with four labels only:
  Architecture, Data model, UX, Polish.
- **Brainstorm's fields on the picks** — demo 05 spreads its ten interventions along one
  axis ("Ship this afternoon → Quarter-long bet") with S/M/L/XL effort badges. Up to 0.17.0
  the plugin gave each candidate a name, one line and `Already exists — <where>`, and
  attached expected impact, effort size, key risks and a success measure only to the
  candidates the user picked. The current text keeps the axis, the deferred judgment and
  detail for picks alone: what carrying the pick out involves, the opening step, its risks
  and the sign that the problem has changed.
- **Reference's four analysis categories** (up to 0.17.0) — demo 07 reports three: Preserved
  exactly / Deliberately changed / Dropped. The current text reads each part as kept,
  reshaped or left out.
- **The deviation log's wrap-up review order** (up to 0.17.0, entries touching the
  structure of the work, what others see or were promised, data or money, or security
  and safety were listed first; since 1.1.0 the reply lists entries waiting on the user
  first, then those that change who is affected, data or money, or what others see or
  were promised) — demo 09's prompt only says to "pick the
  conservative option, log it under 'Deviations', and keep going". The
  current `deviation-log` text keeps the idea for what is the model's to settle (the way that
  binds the user least and can be reversed) and leaves what is the user's to them.

Numeric defaults in these extensions were deliberate initial guesses, not
source-derived, and 1.0.0 drops them; for example the interview cap of 4
questions per round (the **example page's demo 06**, not the talk, asks one question at
a time — "Interview me one question at a time about anything still ambiguous in the
annotation-export feature"; the talk's only count is "ask me 40 questions about the
spec". 4 per round traded that fidelity for fewer round-trips). In 1.0.0 how many
questions and in what form is the model's to judge from the grounds in the text.

Note: "there are no trade-offs" is not applied literally — it means **don't
compromise too early based on yesterday's cost structure**. Model usage fees,
verification time, security, and technical debt are still real.
