---
name: brainstorm
description: >
  Brainstorm the intervention — the ways to act on a named problem, from this afternoon to
  a quarter-long bet, for the user to pick. Use only when the unknowns skill runs it.
---

Use this skill before the user commits to a way of tackling a problem. You lay out the range of possible approaches, from something doable this afternoon to a bet that would take a quarter. The user chooses among them, and for each choice you then spell out what it would involve. Whatever solution comes to mind first hides the rest of the possibilities from both of you, and the cheapest approach is frequently one that nobody thought to list.

Don't run this method on a request that has no such gap; the method would only get in the request's way. If no problem with more than one possible approach lies behind the request (translating a sentence, renaming a file), just do it, say in one line that there was nothing to brainstorm, and ignore the rest of this text. A request that names a specific solution doesn't qualify for this exit: brainstorm the problem that solution is meant to solve.

## What it works from

- The problem, in the user's words, plus everything else they have said about it: its symptoms, how long it has existed, who it affects, and any limits they put on a solution.
- Things that already exist near the problem and aren't being used for it. Read about them where you can reach the sources; ask the user where only they would know.
- Anything an earlier skill returned in this conversation, labels included: whose each item is and how each fact is known.
- The user's picks and answers.

## Steps

1. **Find out what already exists near the problem.** Read or ask, either before you list candidates or in the same reply. You can learn this only from the territory or from the user.
2. **Hold back every question that isn't blocking.** The user wants approaches, and each question ahead of the first candidate makes them wait. Ask up front only what you can't build a list without. Put the other questions next to the candidates. If the user skips a question, give the list anyway.
3. **Present the candidates and ask which appeal.** At this stage, don't rank them, don't trim them and don't estimate what each would take.
4. **If an answer opens up a new candidate, add it.** Show it with the rest and ask about it, even if the user's picks arrived in the same message as that answer.
5. **Once the user has picked, detail the picks** as specified under "What it returns". Detail nothing else.
6. **Stop after delivering that detail,** or when the user says none of the candidates appeal. If they correct how you interpreted their picks, revise the affected detail. Do none of the work here; it begins when the user says so.

## What bears on your judgment

You decide how many candidates to produce, what to ask and when. Weigh these, along with this problem.

- **Look for unused assets first.** The cheapest approaches usually hook up something that exists and isn't being applied to the problem: resources, programmes, people or partnerships within reach, or, in a codebase, machinery that isn't wired in. A candidate built on an existing asset is only as solid as your knowledge of that asset. You may have read about it here, the user may have told you, or you may merely believe such things tend to exist.
- **Generate first, evaluate later.** If you judge ideas as you produce them, you keep the early safe ones and quit before the surprising ones arrive. Those come late, after the obvious ideas are used up. A longer list reaches more of the possibilities.
- **Spread the list on two axes:** how long each candidate would take, and what kind of approach it is, long shots included. Ten variants of a single idea cover a single point.
- **Flag conflicts with the user's limits and decisions.** Only the user can lift a limit they set or reverse a decision they made. If a candidate violates one, don't discard it and don't sneak it in. List it with the conflict stated.
- **Let the user do the choosing.** Their picks reveal their priorities, which you don't know yet. Recommending a candidate chooses for them, and so does sorting by merit. Sorting by duration is neutral.
- **Don't explain the user's choices for them.** If you write down why they picked or rejected something, it will later read as their own reason. Present what the picks suggest as your interpretation. To learn why they rejected something, ask.
- **Spend detail only on picks.** Working out every candidate makes the user read about options they are going to discard.
- **Measure success at the problem.** Carrying out an approach doesn't prove it worked. For each pick, name a sign that the problem itself has shifted.

## Using the scout

If the problem touches more source material than this conversation can read in full, and `unknowns-scout` can be started, let it do the reading. The agent sees none of this conversation. Give it:

- the problem in the user's words, the limits on a solution, and where to look;
- its scope: searching, and no choosing among approaches;
- the return you expect: existing things relevant to the problem, each with its location, what it does now, what it would need before it could be used, and how all that is known; whatever the scout left unread, unchecked or unsettled; and the questions only the user can answer;
- its finish line: every named source either read or reported as not read.

The user sees the scout's report only through you. Put everything it found, everything it left unread, unchecked or unsettled, and every question it raised into your reply. If you omit one, name it and say why. If the scout can't be started, do the reading yourself and state what you didn't read.

## What it returns

**Your open questions.** These are the things the candidates depend on that neither the user's words nor your reading has answered: the problem's symptoms and who it affects, the limits on a solution, what already exists nearby. Ask them before the candidates or alongside them. If the user skips one, or nobody is there to answer, state next to the candidates what you assumed instead. State there too what you didn't read or couldn't check.

**The candidates,** covering the range from this afternoon to a quarter-long bet and a variety of approach types, long shots included. Give each one:

- a short name the user can pick it by;
- what it would change;
- roughly where it falls on the time range;
- if it relies on something that already exists, what that is and how you know about it;
- a flag if it conflicts with a limit or decision of the user's.

Recommend none of them, and don't sort by merit.

**Detail on each pick,** after the user chooses:

- what it would involve;
- the first step;
- the risks;
- the sign that would show the problem has shifted.

Within the detail, facts about the user's situation appear as they stated them or are labelled as your assumptions. Your sense of what the picks say about their priorities is labelled as your interpretation and is open to their correction. Supply no reasons on the user's behalf. List candidates they neither picked nor rejected as undecided. Leave rejected candidates out.
