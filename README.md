# know-your-unknowns

**Language**: English | [한국어](README.ko.md)

> The map is not the territory — the gap is your unknowns.

**The bottleneck of a strong model is not the model — it is keeping the map (the plan) aligned with the territory (the actual situation: its rules, people, material and constraints).** Some of that gap is what you don't know, some is what the AI doesn't know about your situation, and the widest part is what neither of you knows yet. This plugin is for finding that gap while finding it is cheap, before, during and after the work, in any domain — a grant, a policy, an event, a study, a hire, a codebase. It is one skill, `unknowns`, and ten functions it runs: 11 skills and 2 Claude Code agents.

What that buys you, concretely:

- You and the AI find out what you didn't know **before** the work starts, not after it is handed over.
- The work is judged by the outcome you were after, not only by the artifact: called with a task, `unknowns` ends by asking you whether the result achieved it.
- No skill is meant to start unless you call it (the FAQ says what was measured). A function called on a request that has no gap of its kind just does the request and says so in a line. For a short read-back before a request whose result carries weight, see Scenario A.
- Deliverables are **Markdown in the conversation**, and each thing in them is labelled as what it is: what you said, what the AI assumed, what nobody has decided, and, where a result rests on sources, how each fact is known (for example read, general knowledge, not checked).
- When the work departs from the plan, the deviation-log function records each deviation in a file you can open later; it runs when you call it and does not start on its own.

> **Measurement status: unmeasured.** The value contract
> ([`docs/value-contract.md`](https://github.com/ajitta/know-your-unknowns/blob/400af13/docs/value-contract.md), a record since 0.11.0, removed from the tree after 1.1.0) set the bar: this plugin earns its
> place only when it surfaces something you did not already know **and** that changes a
> decision. The plugin ships no in-session measurement of that, so the claims above
> are design intent, not measured outcomes.

It packages the methodology of Thariq Shihipar (Anthropic, Claude Code team). Two sources are the origin: the talk **"Field Guide to Fable"** (AI Engineer World's Fair 2026 keynote) and the example collection **"Know your unknowns"** (11 interactive examples) — https://thariqs.github.io/html-effectiveness/unknowns/. The ten functions cover all 11 original examples (prototypes covers two of them; `unknowns` is the caller, with no original counterpart). For fact-checking details, see [`docs/talk-source.md`](https://github.com/ajitta/know-your-unknowns/blob/main/docs/talk-source.md).

Since 1.0.0 each skill text is written as a function: what it is for, what it works from, the steps where order matters, what it returns, and the grounds the model needs to judge the way itself. The texts were rewritten on 2026-12-08 against Anthropic's skill authoring best practices (1.1.0) and said again in new sentences on 2026-12-09 (1.1.1); 1.1.2 changed when buy-in and `unknowns` hand the check to the independent-reviewer. Runs of the released texts since the rewrite, all on claude-opus-5-5: for 1.1.0, the routing cases of the changed descriptions, and buy-in and quiz in pairs with the 1.0.3 texts; for 1.1.1, after its release, each of the thirteen texts once on a task with lines written for it, tweakable-plan, the scout, buy-in and quiz in pairs with 1.1.0, and the 22 `trigger-*` cases of the eval suite on a copy; for 1.1.2, buy-in in pairs with 1.1.1. One run of a text can show a plain break and measures nothing more; `CHANGELOG.md` has each run's figures and limits. On 2026-12-25 the 1.1.2 texts were run on claude-opus-5-6, each skill at least twice at medium effort and some at high; 1.1.3 changes one sentence of interview, judged in pairs with 1.1.2 at high. 1.1.4 adds one sentence each to blindspot and tweakable-plan, judged in pairs with 1.1.3 at high. The texts were written for claude-fable-5-2 at high effort; since that date they target claude-opus-5-6 at high effort.

---

## Purpose: three cells of what you and the AI know

Every task has two knowers: you and the AI. The plugin borrows the four panes of the Johari window (Open, Blind, Hidden, Unknown), adapted: "self" is you, "others" is the AI, and the knowledge is about the task. It serves three of the four cells, in any domain: research, policy, events, hiring, a personal decision, or code.

| You : AI | Without the plugin | What the functions do | Functions |
|---|---|---|---|
| known : known — both of you know | The request is self-evident; the AI just does it well. | Nothing. No skill starts unless you call it, and a function called on such a request just does it. Scenario A has a line for a read-back before weighty requests. | — |
| unknown : known — you don't know, the AI does | The AI may get it right, but you (or the people who approve it) cannot judge it. | Bring out your gaps or your approvers' gaps. | teach-me, quiz, buy-in |
| known : unknown — the AI doesn't know, you do | You keep correcting the AI until the result comes out. | Ask or read back what the AI does not know or cannot judge, before deciding. | interview, reference |
| unknown : unknown — neither of you knows yet | Output appears, but it is unlikely to be what you were after. The widest cell. | Bring out both sides' unknowns: yours and the AI's own. | blindspot, brainstorm, prototypes, deviation-log, tweakable-plan |

`unknowns` serves all three: it judges which gap matters and calls the function made for it. **Output** is what the AI produces; the **outcome** is the achievement you were actually after. A result can meet every done criterion and still miss the outcome, so `unknowns`, called with a task, ends by asking you whether the result achieved the outcome.

---

## Quick start

Install from the marketplace, inside a Claude Code session:

```
/plugin marketplace add ajitta/know-your-unknowns
/plugin install unknowns@know-your-unknowns
```

Then start a new session (or run `/reload-plugins`) and check it loaded:

```
/unknowns:unknowns
```

If the reply tells you in a few lines what the ten functions are for and how to call them, it has loaded. From there:

- Big or unfamiliar task, in any domain → `Use unknowns and work through this with me: <task>`. Claude states the outcome, the done criteria and the limits for you to correct, shows a plan, and carries the task through to the outcome check.
- Only need one technique → put the word "unknowns" in your request with what you want, for example `unknowns, quiz me on this report`, or type the slash form (`/unknowns:quiz`).
- Several in an order → name them: `unknowns: a blind spot pass, then interview me on what it leaves open`. Each one's result is shown to you before the next builds on it.
- Without "unknowns" or a slash, an everyday request such as `make a plan`, `teach me` or `quiz me` gets an ordinary answer and no skill starts. Five functions also start on their own label: "blind spot pass", "divergent prototypes", "tweakable plan", "deviation log" and "buy-in doc". The same label in other words, such as `record a deviation` or a Korean translation of a label, may start that function too.

Other install paths (clone, copy-a-skill, Desktop) are under [Install](#install) below.

---

## Skills at a glance

Covering the original 11 examples — prototypes covers two, `unknowns` calls the rest.

| Phase | Skill | Cell | What you get | Original example |
|---|---|---|---|---|
| Before | `blindspot` | neither knows | What the territory holds that you did not know to ask about → your request rewritten as a prompt that carries it | Blindspot Pass |
| Before | `teach-me` | you don't know | The terms the task turns on and a way to judge a result → your request rewritten in those terms | Teach Me My Unknowns |
| Before | `interview` | AI doesn't know | Your decisions and the facts only you hold, in your words → a prompt for the work | The Interview |
| Before | `prototypes` | neither knows | Versions that really differ → the requirements your reactions showed | Four Design Directions / Mock |
| Before | `brainstorm` | neither knows | Ways to act, from this afternoon to a quarter-long bet → detail on your picks | Brainstorm the Intervention |
| Before | `reference` | AI doesn't know | The AI's reading of your reference, part by part, for you to correct → a plan | Point at a Reference |
| Before | `tweakable-plan` | neither knows | A plan that leads with the decisions you might change | The Tweakable Plan |
| During | `deviation-log` | neither knows | A record of where the work left the plan | Implementation Notes |
| After | `quiz` | you don't know | Which parts of the work you can answer for, and where to read again | Quiz Me Before I Merge |
| After | `buy-in` | you don't know | A document that answers your approvers with evidence and names the open items | The Buy-In Doc |
| All | `unknowns` | all three | The caller: one function, several in an order, or a task carried to the outcome check | — |

---

## Install

The plugin is `unknowns`. Say "unknowns" in the request, or use the slash form: Claude Code uses `/unknowns:<skill>`, Codex `$unknowns:<skill>`. Everyday requests without either get an ordinary answer, not a skill.

**Checked by the owner on 0.12.2 (2026-10-28):** the claude.ai install through Add marketplace, which also reaches the Claude mobile app, and the ChatGPT zip upload with a skill called from ChatGPT mobile. **Checked by the owner on 0.14.0 (2026-11-26):** the claude.ai Add marketplace install, the Codex CLI marketplace install and the ChatGPT desktop marketplace install, each with the plugin installed and its main skill starting; Claude desktop; and the ChatGPT zip upload of 0.14.0. **Checked by the owner on 1.0.0 (2026-12-02):** the install in Claude Code, on claude.ai and in the Claude desktop app. **Not yet checked by the owner:** the claude.ai zip upload (not needed when the marketplace route is used); on 1.0.0, the Codex CLI and ChatGPT desktop marketplace installs, the ChatGPT zip upload, ChatGPT mobile and the Claude mobile app; any route on 1.0.1 or any later version. Recorded automated runs, not owner checks: the Codex CLI with this plugin on 0.10.0, 0.12.1, 0.12.3 and 0.13.0–0.13.4, and an install into an empty Claude Code config from both marketplaces (this repository and `ajitta/claude-plugins`) on every release from 0.13.2 to 1.0.3 (1.0.2 was merged without a release of its own) and on 1.1.2 and 1.1.3 (no such run is recorded for 1.1.0 or 1.1.1); see `CHANGELOG.md`.

**Model:** since 2026-12-25 the texts target claude-opus-5-6 at high effort, and the runs that judge a change are made on it. The model's default is medium: the first runs of that date were mostly made there, the later ones at high and a few at xhigh. The texts of 1.0.0 were written for claude-fable-5-2 at high effort and run on it in Claude Code for that release; from 2026-12-08 to 2026-12-25 changes were judged on claude-opus-5-5 at high effort. Other models and effort levels can load the plugin; nothing is promised for them, and no check on GPT 6.2 Sol is made for a release any more.

### claude.ai web and Claude desktop

1. Open Customize › Plugins › Add › Add marketplace and enter `ajitta/know-your-unknowns`.
2. Open Discover, select the `unknowns` plugin, and select Add. Adding the marketplace alone does not install the plugin.
3. Say "unknowns" in the request, for example `unknowns, blind spot pass on our grant application`.

Instead of steps 1 and 2, use Customize › Plugins › Add › Upload plugin with [know-your-unknowns.zip](https://github.com/ajitta/know-your-unknowns/releases/latest/download/know-your-unknowns.zip). Use the Plugins upload, not the Skills upload. [Claude's official installation guidance](https://support.claude.com/en/articles/13837440-use-plugins-in-claude) says web/Desktop plugins are saved to your account and follow you across supported surfaces. For this plugin the owner uses the Add marketplace route, which reaches the mobile app, so no zip upload is needed; the zip upload route and desktop sync are not yet checked.

### Claude mobile

1. Install the plugin on claude.ai web as above.
2. Open the mobile app with the same account and say "unknowns" in the request.
3. Check that the reply says in a line which function it took. The owner reports this route working with the Add marketplace install on 0.12.2 (2026-10-28); no zip upload is needed.

### Claude Code

1. Run inside a Claude Code session:

   ```
   /plugin marketplace add ajitta/know-your-unknowns
   /plugin install unknowns@know-your-unknowns
   ```

2. Start a new session or run `/reload-plugins`.
3. Invoke `/unknowns:unknowns` and check that it tells you what the ten functions are for.

### Codex CLI

1. Add the marketplace and plugin:

   ```
   codex plugin marketplace add ajitta/know-your-unknowns
   codex plugin add unknowns@know-your-unknowns
   ```

2. Ask with a scoped skill name, for example `$unknowns:unknowns`, followed by the task.
3. Check the reply; the owner checked this route on 0.14.0 (2026-11-26).

### ChatGPT desktop (with Codex) and mobile

The owner checked the zip upload with a skill called from ChatGPT mobile on 0.12.2 (2026-10-28); the owner checked the desktop marketplace route on 0.14.0 (2026-11-26).

1. **Upload the zip on the web (web and mobile).** Download [know-your-unknowns-openai.zip](https://github.com/ajitta/know-your-unknowns/releases/latest/download/know-your-unknowns-openai.zip) and upload it on chatgpt.com with the plugin zip upload. The plugin is saved to your account for ChatGPT web and mobile. This zip carries the OpenAI manifest, skills, and listing assets. Uploads do not update themselves; upload each new release again.
2. **Add the marketplace in the desktop app.** In the app's Codex plugin interface, add the GitHub marketplace `ajitta/know-your-unknowns` or a local clone, then select and add `unknowns`. This route installs into the desktop app's local Codex folder; it is not saved to your account for web/mobile access. Updates arrive through the marketplace.

### Windows

1. Use the route for your host above with the same package.
2. No Python or shell is required by the installed plugin: it ships instructions and listing assets only.
3. Developers building from source need Python; use `py -3` where the development commands below say `python3`. The plugin's behavior inside a host on Windows was run only in Claude Code.

### What works where

- All eleven skills deliver Markdown in the conversation. You react in your own words or by the labels a reply gives its items, and what you said, what you left open and what you never reacted to stay labelled apart in what comes next. Where a file cannot be written, the reply says so and gives the content in the conversation.
- The two named agents run in Claude Code and, according to Anthropic's [plugin documentation](https://claude.com/docs/plugins/platform-support), in Cowork (not yet checked with this plugin); chat on claude.ai web, in the desktop app and on mobile cannot start them. Where no agent can be started, the assistant does the reading itself. Where the independent-reviewer agent cannot be started, including on a host that starts other agents but not this plugin's, the assistant does the check itself, says so, and says that a check of work it produced is the producer's own. A general subagent that a host starts in the reviewer's place, as Codex did in recorded runs, does not carry the independent-reviewer agent's instructions and is not this check.
- The installed package has no hooks or scripts on any surface. A version that has to be run, or is too long to read in the conversation, is written to a file when the host supports it.
- The deviation log is a file you can open later, when files are available; its name is the one you give, the one the work already uses, or a new one beside the plan. Otherwise the entries are given in the reply in the form to be saved.
- quiz writes its answer key before it asks, and may save it to a file. A host that displays tool calls in full can show that file's content before you answer; if yours does, keep tool output collapsed until the grading.

### Run straight from a clone

Use the generated plugin folder:

```bash
git clone https://github.com/ajitta/know-your-unknowns.git
claude --plugin-dir ./know-your-unknowns/plugins/unknowns
```

The committed generated output is ready to load. After editing source files, regenerate it with the commands in Develop.

### Copy individual skills

Copy complete folders from `plugins/unknowns/skills/<name>/`, including their `agents/openai.yaml`. Each skill folder is self-contained. Copy `unknowns` with any function you copy: five functions (brainstorm, interview, quiz, reference, teach-me) start only when `unknowns` runs them or on a slash command, and nothing is promised for a function installed without it.

The same folders serve a Claude Code `.claude/skills/` copy: the texts name the two agents without the plugin's prefix. Optional agent prompts come from `claude-code/agents/*.md` into `.claude/agents/`. Invocations become `/unknowns` or `/quiz`.

For hosts accepting one skill at a time through Customize › Skills:

```bash
python3 scripts/build-skill-zips.py
```

Upload `dist/unknowns.zip` and the `dist/<skill>.zip` files you want beside it. They carry the same descriptions as the plugin, each 200 characters or fewer and kept in `scripts/skill-descriptions.json`; the tests check that the two copies match and that each description ends with its gate.

### Updating

For the self-hosted marketplace:

```
/plugin marketplace update know-your-unknowns
/plugin update unknowns@know-your-unknowns
/reload-plugins
```

Installed updates require a plugin version change. Uploads must be replaced with a newer archive.

**1.0.0:** the `unknowns-loop` skill is removed, with no alias; `unknowns` takes its place. The word "unknowns" now starts `unknowns`, which runs the function your request names, so `unknowns, quiz me on this` still works. A function named in words with no "unknowns" and no slash ("use the interview skill") no longer starts it. Replace uploaded zips, and upload `unknowns` with any function you upload.

Everyday phrases that used to start a skill (for example `make a plan`, `quiz me`, `interview me`, `run the operating loop`) no longer do. Say "unknowns" in the request, use a function's label where it has one, or use the slash form; without them the request is answered normally, without a skill. The catalog [ajitta/claude-plugins](https://github.com/ajitta/claude-plugins) is an alternative marketplace: its install name remains `unknowns@ajitta`.

Two skills renamed in 0.12.0 keep their names: `notes` is `deviation-log` and `plan` is `tweakable-plan`. Type `/unknowns:deviation-log` and `/unknowns:tweakable-plan` (Codex: `$unknowns:deviation-log`, `$unknowns:tweakable-plan`).

Upgrading from 0.1.x, when the plugin was named `field-guide`: run `/plugin uninstall field-guide@ajitta`, then install `unknowns` as in Quick start. The old repository URL (`ajitta/field-guide`) redirects, and the old skill names map `reference-map` → `reference` and `impl-notes` → `deviation-log` (named `notes` until 0.12.0); the old `loop` has no successor of the same shape, and `unknowns` with a task is what replaces it.

---

## Skill-by-skill usage

Each section says when to call the skill, how, and what its text asks to come back. The runs for 1.0.0 were one task a function, and some of these things were missed on single tasks (`CHANGELOG.md`, 1.0.0). How the AI gets there (how many questions, in what order, in what form) is its own to judge from the grounds in the skill's text, so two runs need not look alike.

### 1. `/unknowns:unknowns` — the caller

**When**: You want the method and not an ordinary answer. Large or unfamiliar work with a fuzzy goal (launching a programme, planning an event, a study, a product feature), or one technique, or several in a row.

**Invoke**:
```
/unknowns:unknowns Start a tool library for our apartment complex, run by volunteers
```
Triggers: "unknowns"; in Korean "unknowns로 같이 진행해줘"

The word used in passing ("there are too many unknowns in this estimate") is not a call. A bare `/loop` is Claude Code's built-in interval runner and has nothing to do with this plugin.

**What follows the word decides what you get**, and the reply says in a line which it took:

- **Nothing after it**: a few lines on what the ten are for and how to call them. For the rest of the conversation the skill's text stays in effect for when you call it again; a request you make without calling it is done as any request is.
- **A request one function covers** (`unknowns, quiz me on this`): that function, and nothing beyond it.
- **Several named in an order**: those functions in that order, each one's result shown to you before the next builds on it, and nothing beyond the last.
- **A task**: the task carried through. Before the work, the outcome, the done criteria and the limits (what has to stay working, what may be spent or changed), each in your words or shown as the AI's assumption, with what it does not know about your situation, for you to correct, and a plan you have seen; the work starts on your word, or at once where the task is clear and little rests on it. During it, a record of where the work left that plan. With the result, in the reply that hands it over, anything in it about your situation that you neither gave nor confirmed is labelled as the AI's, and each fact that neither you nor your material gave says how it is known. After it, each done criterion and limit set against evidence you can open, and the **outcome check**: your own word on whether the result achieved what you were after. Which functions it runs on the way, and which it leaves out, is its judgment, said in a line each with why so that you can correct it.

---

### 2. `/unknowns:blindspot` — what neither of you knows about the territory

**When**: Before starting work whose territory you have not checked: a funding call, a new policy, an unfamiliar module or library. When you're in the "I don't know what I don't know" state.

**Invoke**:
```
/unknowns:blindspot Our first city arts grant: a mural programme at three library branches
```
Triggers: "blind spot pass"

Call it through the word too: `unknowns, what am I missing in this funding call?`; in Korean `unknowns로 사각지대 조사해줘`.

**What you get**: It first asks what you are sure of, what you are only assuming and what you cannot judge, because your account given before the findings is what shows afterwards which findings were new to you; if you decline, you still get the whole search. It then reads the sources your request touches (in Claude Code it can hand a large body of sources to the `unknowns:unknowns-scout` agent) and returns a verdict on each thing you said, its own assumptions labelled as its own, and the findings ordered by how likely the work is to meet each and how much breaks if it does, each with why it bites here and how it is known. It says where it did not look.

**Key deliverable**: your request **rewritten as a prompt** that carries all of this and is complete enough to send as it stands, with your decisions in your words, the choices that are yours left unmade, and what is not checked, or known only as general knowledge, written as a check to make before the work. It ends there; none of the work is done.

**Tip**: It works the same on code — e.g. `unknowns: blind spot pass before adding Kakao OAuth to the auth module, look at git history and tests/`. If you need to learn a field's vocabulary itself, teach-me below is the better fit.

---

### 3. `/unknowns:teach-me` — the words of a field you don't know

**When**: When all you can say is "make it better". When you don't know the field's terminology and your requests come out vague, or you cannot judge the result.

**Invoke**:
```
/unknowns:teach-me Video color grading. I'm a complete beginner
```
Call it through the word: `unknowns, teach me video color grading`; in Korean `unknowns로 가르쳐줘`.

**What you get**: the shape of the field as far as your task needs it; the terms the task turns on, each with what choosing it one way or another changes; a way to judge a result that you can apply yourself; and how each fact is known, with figures and rules that someone else sets labelled *not checked* when they come from memory. It ends with **your request rewritten in those terms**, complete enough to send to whoever will do the work, with what you said in your words and what the AI supplied labelled as an assumption to confirm. The same works for a lease, a research method or a coffee roaster's jargon.

---

### 4. `/unknowns:interview` — what only you know, before anything is decided

**When**: The work is underdetermined and the answers sit with you: your constraints, the people involved, local rules, your priorities. Right after a blindspot pass.

**Invoke**:
```
/unknowns:interview A two-day reunion for 40 relatives from four countries. Nothing is decided
```
Call it through the word: `unknowns, interview me before you plan the reunion`; in Korean `unknowns로 인터뷰해줘`.

**What you get**: It reads the material first, so that it asks only what the material cannot answer, then asks for the decisions that are yours and the facts only you hold that the shape of the work turns on or that bear on harm that cannot be undone. How many questions, in what order and in what form is its judgment; how far to go beyond those is yours to say. It ends with two things that say the same: **what it found, in a form you can check at a glance, and a prompt for the work**. In both, what you decided stands in your words with your reason, what you left open stays open with nothing chosen for you, and what went unanswered is labelled as that, with what the work does in each case.

**Tip**: Want a deep interview? Say so (`grill me on this, as far as it takes`). For a feature: `unknowns, interview me about the OAuth work, architecture questions first`.

---

### 5. `/unknowns:prototypes` — versions to react to

**When**: When you can't describe what you want in words ("I'll know it when I see it") and several versions to react to would show it, in the design-thinking sense of a prototype: a job description, an event format, a campaign, a plan, a report layout, a dashboard, an API.

**Invoke**:
```
/unknowns:prototypes Our first head of operations. I can't write the job description, give me 4
```
Triggers: "divergent prototypes"

Call it through the word too: `unknowns, give me 4 versions of the job description`; in Korean `unknowns로 시안 만들어줘`.

**What you get**: the versions in the first reply, as many as you asked for, each built on a different idea said in a line, with its parts labelled so that you can react part by part. What you have already decided is the same in every version; a detail you have not given stands as a visible placeholder or labelled as made up for the showing. A version that has to be run or is too long for the conversation is written to a file. It asks what you would keep and what you would drop.

**How to react**: Say a combination like `scope from the second + tone from the fourth + the reporting line from the first`. It returns the **requirements your reactions showed**, for you to confirm: what you said outright in your words, what you kept and dropped, what it inferred labelled as its reading, and what you never reacted to listed as that and not as kept. The thing itself is not made here; the work starts from the requirements you confirmed.

**Tip**: If the versions are too alike, say so and ask for ideas further apart. Works for code architecture comparisons too: `/unknowns:prototypes event-driven vs polling vs push, side by side as skeletons`.

---

### 6. `/unknowns:brainstorm` — the ways to act on a problem

**When**: You know the problem but not what to do about it. Before jumping on the first idea.

**Invoke**:
```
/unknowns:brainstorm Our choir fell from 60 to 35 regular members in two years. Things to try this season
```
Call it through the word: `unknowns, brainstorm what our choir could try this season`; in Korean `unknowns로 브레인스토밍해줘`.

**What you get**: what the AI does not know that the candidates turn on, asked before or with them; then the candidates, spread **from this afternoon to a quarter-long bet** and over kinds of approach, the unlikely ones included, each with a label to pick by, what it would change, and what it builds on where something already exists. None is recommended and the order is not one of merit. You say which ones resonate; only then does each pick get what it would take, a first step, what could go wrong and what would show that the problem has moved. It ends there; the work starts on your word.

---

### 7. `/unknowns:reference` — a reference, read back before anything is built from it

**When**: You have an example to build from: another organisation's policy, a past proposal, a contract template, a competitor's product, example code, a mockup.

**Invoke**:
```
/unknowns:reference The neighbouring town's library volunteer policy. Write ours, we're much smaller
```
Call it through the word: `unknowns, use this policy as a reference for ours`; in Korean `unknowns로 이거 참고해서 만들어줘`.

**What you get**: the AI's **reading of the reference**, all of it that it could reach: what it is for as a whole, then its parts, each with what the part does, where it stands, and what the AI proposes becomes of it in your version (kept, changed and why, or left out and why). Parts that look the same and would behave differently in your setting are named, and so is each place where your request already differs from the reference. Then a plan for the new thing that rests on that reading and carries over how the reference checks itself. You confirm the reading and the plan or correct them; a correction is answered with both revised. None of the new thing is made until you have.

**Tip**: Porting code works the same way — e.g. `/unknowns:reference legacy/billing.py, port it to TypeScript in the new service`. A screenshot or a real example of the desired output also serves as a reference.

---

### 8. `/unknowns:tweakable-plan` — a plan that leads with what you might change

**When**: The looking and the asking are done and you need a plan before the work.

**Invoke**:
```
/unknowns:tweakable-plan Launch the community garden on the city lot: 20 beds, a shed, water, 50 households waiting
```
Triggers: "tweakable plan"

Call it through the word too, naming the label so that `unknowns` takes this function: `unknowns, a tweakable plan for the garden launch`; in Korean `unknowns로 tweakable plan 세워줘`.

**What you get**: At its head, what the work is for, what counts as done, what has to stay working and what may be spent or changed, each in your words or as the plan's assumption or a question to you, and the part of the plan that rests on the thinnest evidence. Then the **decisions most likely to change and most built on, first**, ahead of everything that follows from them: yours in your words and not offered back as a choice; the plan's own labelled as the plan's, with the alternatives not taken and why; and the ones only you can settle put as questions. Then what follows, briefly, in the order the work is done. It asks you to approve the plan or say what to change, and shows the whole plan again after a change. Work that holds no decision you might still change gets a short plan instead, with a line saying why.

---

### 9. `/unknowns:deviation-log` — where the work left the plan

**When**: When the work hits something the plan or spec didn't cover. It runs when you call it, and does not start on its own.

**Invoke**:
```
/unknowns:deviation-log The renovation closed the community hall, so the year-end event moves to the school gym (no elevator)
```
Triggers: "deviation log"

Call it through the word too: `unknowns, log this change of venue`; in Korean `unknowns로 이탈 기록해줘`.

**What gets recorded**: a dated entry for each deviation, in a file you can open later. In each entry, what can be checked against the work: what was found, what the plan had (quoted, with whose it was), what else in the plan was built on it, and what the work now does. Apart from these, labelled as the AI's account: why that course and what else was considered, and what in the choice is a guess about something only you can judge. A wording fix or a step carried out as written is not a deviation and gets no entry.

**The plan and the reply**: the plan is changed as the record says and in no other way, with each change labelled as the AI's or as waiting for you. The reply says where the record is and lists the entries that wait for you first, then those that touch what others see or were promised, data or money, or the people affected. Whether the work then goes on is as you asked.

---

### 10. `/unknowns:quiz` — whether you can answer for the work

**When**: Right after a big piece of delegated work, just before presenting, submitting, signing or merging it. When you're wondering "could I actually explain this?".

**Invoke**:
```
/unknowns:quiz The market analysis you wrote. I present it to the board tomorrow
```
Call it through the word: `unknowns, quiz me on the market analysis`; in Korean `unknowns로 퀴즈 내줘`.

**What you get**: an explanation of the work, then questions on the calls you would have to make. Nothing is graded or explained until every question has its answer or has been passed over; then the answer key written beforehand is shown and each answer is graded against it, with the place to read again for each one missed; if you end the quiz early, what you answered is graded then. Last, **where you stand, part by part**: what you can answer for, what you cannot yet, what is yours to verify because the work does not show it, and what was not asked about. Another try, with new questions on the parts you missed, is yours to take.

If quiz finds a defect in the work and a question turns on it, it tells you at the first question that something was found and that presenting should wait for the grading; stop the quiz and it tells you at once.

---

### 11. `/unknowns:buy-in` — a document for the people who approve

**When**: The work is done and you need **approval** from someone who has not seen it: a director, a funder, a client, a committee, code reviewers.

**Invoke**:
```
/unknowns:buy-in The hybrid-work policy. My director signs; the COO rejected a similar one last spring
```
Triggers: "buy-in doc"

Call it through the word too, naming the label so that `unknowns` takes this function: `unknowns, a buy-in doc for my director's sign-off`; in Korean `unknowns로 buy-in doc 만들어줘`.

**What you get**: It asks what you know about the approvers and it cannot (who decides, what each cares about or has objected to before), then returns a **document for them to read**, shown to you first. It leads with the result, shown or stated; then what they are asked to decide, each concern with its answer (resting on evidence they can open, on your statement, or standing as not yet answered), the done criteria set against the state of the work, and with them the agreed limits the approvers already know of or you want shown (the other limits come to you beside the document; a limit the work did not meet is an open item in the document either way), the open items each stated plainly, and who checked it and what the check found. In Claude Code the check can go to the `unknowns:independent-reviewer` agent. Beside the document, for you alone: which concerns are the AI's guesses, and what is still to find out about the approvers. Where quiz closes your own gaps, buy-in closes the approvers'.

---

## Using the agents

Agents are specialists that run in a separate context. Name them in natural language, or address them by their plugin-scoped id — `unknowns:unknowns-scout` and `unknowns:independent-reviewer` — which is what the Agent tool's `subagent_type` and the `@agent-unknowns:unknowns-scout` mention form both expect. A bare `unknowns-scout` is rejected as `subagent_type`.

The named agents run in Claude Code and, according to Anthropic's documentation, in Cowork (see What works where). Both declare no tool list, so they inherit every tool your session allows, and their prompts carry no read-only rules. If you want them confined, use your own permission settings or sandbox.

What you read is your assistant's retelling of the agent's report, not the report itself. If you want each finding with how it is known (read, ran, inferred, not checked), ask to be shown the report as it came back. In the runs made for 1.0.0 to 1.0.3, a request to show the reviewer's report brought it back whole in four runs of five, and a request to the scout for what could go wrong brought back a summary with nearly all of those labels gone in four runs of four. The two requests went to different agents on different tasks, so the wording of the request is the likely cause and not a measured one.

**unknowns-scout** (the search):
```
Use the unknowns-scout agent — investigate what I'm missing in the funding call and our draft
Scout the auth module with the unknowns-scout agent
```
`unknowns`, blindspot and brainstorm can hand it a search that spans more sources than the conversation can hold read in full. Otherwise it runs only when you name it: other workflows asking for an exploring or research subagent get their own agent, Explore or a general agent. It sees nothing of your conversation, so it works from what it is handed: the request, the assumptions to check, the sources. It returns a verdict on each assumption, the findings ordered by how likely the work is to meet each and how much breaks if it does (each labelled as read, ran, inferred, general knowledge, not checked or unsettled), what it did not read or check, and the request rewritten as a prompt for the work.

**independent-reviewer** (the check by someone who did not produce the work):
```
Use the independent-reviewer agent — check the gala plan against the board's four goals
Run the unknowns independent-reviewer on this branch against its plan
```
It treats the producer's account **as claims only** and checks each against the work itself and its sources: the document, the figures and what they were drawn from, and for code by reading it and running the tests. It returns: whether the work is likely to achieve what it was for; each done criterion and agreed limit as met, partly met or not met, with what that rests on; each recorded deviation from the plan judged, and each deviation that shows in the work and stands in no record; each claim as confirmed, contradicted, could not be confirmed or not checked; what is wrong, most serious first; **what it checked and found sound** (silence is indistinguishable from not reviewed); and what it did not check. With no done criteria or outcome handed to it, it reports them as not judgeable instead of rebuilding them from the work. General bug and security hunting on code belongs to `/code-review` and `/security-review`; run those alongside. buy-in and `unknowns` can call it. Otherwise it runs only when you name it: an unnamed "independent review" goes to your other review tools or a general agent instead.

---

## Recommended scenarios

**Scenario A — a request both of you understand** (fix the typos, rename a variable, a clear one-step task): no skill. Claude does it directly. Since 1.0.0 no skill text holds a read-back for such requests: nothing loads unless you call it. **Tip:** to get a short read-back before every request whose result carries weight (a migration going to production tonight), put this line in your own `CLAUDE.md`:

```
Before doing a request whose result carries weight (it ships, is sent or is hard to undo), reply with only a 2-3-line read-back (the request, your assumptions, what counts as done) and wait for my confirmation; just do self-evident requests.
```

To get it in one conversation only, paste this sentence as a message instead:

```
For this conversation: before doing a request whose result carries weight (it ships, is sent or is hard to undo), reply with only a 2-3-line read-back (the request, your assumptions, what counts as done) and wait for my confirmation; just do self-evident requests. When that work is finished, mark each done criterion with its evidence and ask me whether the result achieved the outcome.
```

Which one to use: the `CLAUDE.md` line works in every conversation, so use it when you always want to confirm weighty requests before they are done. The pasted sentence works only in the conversation you paste it into, so use it for one piece of work that matters. The pasted sentence also asks you, when that work is finished, whether the result achieved what you were after; the `CLAUDE.md` line does not ask that. What was measured for 1.0.0 (Claude Code, claude-fable-5-2, high effort, three runs each): in six runs of six the reply waited for confirmation and ran no method. The read-back was 658 to 784 characters, longer than "2-3 lines" suggests. What the model does on such a request with neither was not measured.

**Scenario B — medium code task** (unclear bug cause, half-familiar module):
```
unknowns: a blind spot pass on "cart totals are occasionally wrong" in checkout/, then interview me on what it leaves open
→ (review the prompt it ends with)
/unknowns:tweakable-plan
→ implement
/unknowns:quiz
```

**Scenario C — big, unfamiliar work** (a new programme, an event, a first-time process):
```
/unknowns:unknowns Start an in-house mentoring programme for 80 people. I'm the only HR person
```
Claude states the outcome, the done criteria and the limits for you to correct, shows a plan, does the work on your word with a record of where it left the plan, sets each criterion against evidence and asks you the outcome question. Which functions it calls on the way is its judgment, said each time.

**Scenario D — a new field** (design, research, a decision you cannot yet frame):
```
/unknowns:teach-me YouTube thumbnail design. Start with the vocabulary
/unknowns:prototypes 4 channel-art variants, different philosophies
/unknowns:brainstorm Channel growth has stalled. Things to try this month
```

**Scenario E — aim higher than the task you typed** (you suspect the request is smaller than what it is for: the "goal beyond the goal" from Felix Rieseberg's [How to be more ambitious](https://felixrieseberg.com/how-to-be-more-ambitious-a-tutorial-for-humans-with-models/)):
```
/unknowns:brainstorm Building our quarterly review deck takes a week. What could we do instead, from this afternoon to a quarter-long bet?
→ (say which ones resonate)
/unknowns:blindspot <the direction you picked>
→ (review the prompt it ends with)
```
brainstorm spreads candidates from a fix for this afternoon to a quarter-long bet and leaves the choice to you, so a bigger goal is one you pick, not one the AI adopts for you. blindspot then checks the assumptions behind your pick and ends at a rewritten prompt. To run that prompt the way a field's best practitioners would (the rawest data, their methods, a check by something other than the AI and you), one option is `dia-techne` from [dialectic-skills](https://github.com/ajitta/dialectic-skills).

---

## Troubleshooting (FAQ)

**Q. A skill did not start.**
`unknowns` starts when you call it by the word "unknowns", and it then runs the function your request names. Five functions also start on their own label (listed under each above), and any skill starts on its slash form. An everyday request without these, such as `make a plan`, `teach me`, `quiz me` or `show me options`, is answered normally without a skill; that is by design, so the plugin does not take over ordinary requests. A function named in words alone ("use the interview skill") does not start either. The slash form is the most certain: `/unknowns:blindspot`. Right after installing, start a new session or run `/reload-plugins`. With many skills installed there is a second cause: Claude Code gives the skill listing a budget (1% of the context window by default) and, when it overflows, keeps descriptions only for the skills you use most (recency-weighted) and lists the rest by name alone. In one measured run on much earlier descriptions with every unknowns description dropped, 9 of 11 English trigger cases still fired ([docs/trigger-eval-crowd-2026-09-30.md](https://github.com/ajitta/know-your-unknowns/blob/400af13/docs/trigger-eval-crowd-2026-09-30.md)); it was not measured on the descriptions of 1.0.0. `/doctor` shows the listing's cost; raise the budget with the `skillListingBudgetFraction` setting (e.g. `0.02`), or set other rarely used skills to `"name-only"` in `skillOverrides` (which does not apply to plugin skills, so it frees room rather than protecting these). The eval suite's `--crowd N` option measures this case.

**Q. A skill started when I did not call it.**
What loads was measured once for 1.0.0, one run a case. A label said in other words can start its function: a Korean request for a document to persuade an approver (`결재받을 수 있게 설득 문서 만들어줘`) loaded buy-in with no "unknowns" in the message, three runs of three, and that is intended. In two cases `unknowns`, asked in Korean for a plan and in English for help getting sign-off, ran interview and not tweakable-plan or buy-in, two runs of two each. That is not counted as a miss (owner decision 2026-12-02): neither request names a function, so `unknowns` asked first what only you can answer, with the plan or the document to follow your answers. It says in a line which function it took, so name the function or its label when you want that one.

**Q. Can I type `/blindspot` instead of `/unknowns:blindspot`?**
Yes for most of them. A plugin skill is reachable both by its scoped name and by its bare name, as long as no other command already uses that name — so `/blindspot` and `/quiz` work out of the box. Claude Code ships its own `loop` skill (the recurring-interval runner), which is unrelated to this plugin. The scoped form is never ambiguous, which is why this README uses it throughout.

**Q. I installed this as field-guide before.**
That's the old 0.1.x name. Follow the field-guide line under Updating above: uninstall, then reinstall.

**Q. Where do the deliverables appear?**
As Markdown in the conversation. Reply in your own words or by the labels the reply gives; the assistant writes the next prompt, requirements or plan from what you said. A version that has to be run can be written to files when the host supports it.

**Q. Where does the plugin differ from the original material?**
[`docs/talk-source.md`](https://github.com/ajitta/know-your-unknowns/blob/main/docs/talk-source.md) has a table separating "verified directly from the source" from "extended during authoring".

---

## Repository layout

```
skills/<name>/                 source: SKILL.md, agents/openai.yaml
claude-code/agents/             source: Claude Code agent prompts
plugin-manifest.json           source manifest, currently 1.1.4
packaging/                     shipped README, listing icon, OpenAI interface and SVGs
.claude-plugin/marketplace.json marketplace -> ./plugins/unknowns
plugins/unknowns/               generated Claude plugin; the installed payload
releases/know-your-unknowns.zip generated Claude archive, top folder unknowns/
releases/know-your-unknowns-openai.zip
                               generated OpenAI archive, skills and listing assets only
plugin-release.json            generated version and content digest
tools/package.py               validate, regenerate, or check the committed output
scripts/build-skill-zips.py     optional individual skill uploads
tests/                         developer checks
evals/                         model eval cases, manual and multi-turn runners
docs/                          maintainer documents: handoff, authoring guide, trigger matrix, sources
```

## Develop

Edit source files, then regenerate; never hand-edit `plugins/unknowns/` or the archives:

```bash
python3 tools/package.py
python3 tools/package.py --check
python3 -m unittest discover -s tests -v
claude plugin validate --strict plugins/unknowns
claude plugin validate --strict .
python3 evals/run-manual.py --verify
python3 evals/run-multiturn.py --verify
```

A non-empty `## [Unreleased]` entry in CHANGELOG.md permits changed shipped content to be rebuilt at the same version and updates `plugin-release.json`. Without that entry, changed content requires a version bump, and on a pull request CI's `version-bump` job asks for one either way. `--check` always rejects stale generated files, archives, or the digest record; rebuild first.

Release: bump `plugin-manifest.json` and the version in the layout above, move the Unreleased entry under the new version, rebuild, and merge with green CI. An annotated `unknowns--vX.Y.Z` tag then triggers the release workflow, which validates and attaches both committed zips; no release is created by a local build.

Text uses UTF-8 and LF. Release archives use ZIP_STORED with fixed timestamps and modes for byte reproducibility. The packager is standard-library-only and supports Python 3.7+; the optional individual-skill helper uses Python 3.9+.

The developer tooling test matrix runs on Ubuntu and Windows; strict plugin validation runs on Ubuntu. Routing results in `docs/trigger-matrix.md` and in `CHANGELOG.md` refer to the versions they name. Structural checks do not measure the skills' behavior, loading, or uploads. The eval suite under `evals/` was written for the texts before 1.0.0 and was not run for 1.0.0; its graders were sorted against the 1.0.0 texts on 2026-12-02 and revised on 2026-12-03, 2026-12-08, 2026-12-09, 2026-12-11, 2026-12-18 and 2026-12-22 to match the current texts. The suite as a whole has not been run since; on 2026-12-21 the 22 `trigger-*` cases were run on a copy of 1.1.1, once with the plugin and once without, which gives no verdict on a grader; `evals/README.md` says how to read it now.

---

## Attribution and license

This plugin is an independent, third-party work. It is **not affiliated with, sponsored by, or endorsed by Anthropic PBC.**

The methodology, example titles and quoted prompt lines it builds on come from the "Know your unknowns" example collection, Copyright 2026 Anthropic PBC, licensed under the Apache License, Version 2.0 — https://www.apache.org/licenses/LICENSE-2.0. Short quotations from the "Field Guide to Fable" talk are used as brief attributed quotations. The plugin's own code and prose are MIT-licensed; `LICENSE` carries the full MIT text, and `NOTICE` carries the Apache-2.0 attribution notice with a link to that license's text.

---

## Sources

- Example collection: https://thariqs.github.io/html-effectiveness/unknowns/ ("Know your unknowns")
- Source repository: https://github.com/ThariqS/html-effectiveness
- Parent essay: https://thariqs.github.io/html-effectiveness/ ("The unreasonable effectiveness of HTML")
- Talk: https://www.youtube.com/watch?v=9fubhllmsBU (AI Engineer World's Fair 2026)
- This plugin: https://github.com/ajitta/know-your-unknowns
- Verification details and related literature: [`docs/talk-source.md`](https://github.com/ajitta/know-your-unknowns/blob/main/docs/talk-source.md)
