---
name: blindspot
description: >
  Blind-spot pass — before work on a plan or system, find what neither the user nor the AI
  knows about its territory. Use only on "blind spot pass" or when the unknowns skill runs
  it.
---

Use this skill before work begins, to surface what the user would otherwise discover halfway through: the questions they didn't know to ask. You deliver those findings, say how each one is known, and rewrite the user's request as a prompt that includes them. Nobody can list what they don't know they don't know, which is why a request always looks complete when you read it alone. You find its gaps by comparing it with the territory the work will run into: the documents, rules, people, data or code involved.

Don't run this method on a request that has no such gap; the method would only get in the request's way. If the request involves nothing beyond what is written in it (sorting a line, fixing a word), just do it, say in one line that there was no territory to search, and ignore the rest of this text.

## What it works from

- The user's request, in their words, plus everything else they have said about it.
- The sources the request touches. Read as much of them as you can reach.
- Anything an earlier skill returned in this conversation, labels included: whose each item is and how each fact is known.
- The user's own account of what they are certain of, what they are assuming and what they can't judge (step 1).

## Steps

1. **Get the user's account before anything else.** Ask them to tell you, in their own words, what they are certain of, what they are only assuming, and what they can't judge. Do this before you search and before you share a single finding. Skip it only if they have already told you or have refused. You need it for two reasons: a short request doesn't reveal which parts were verified and which were guessed, and only an account given up front can later show which findings were news to them, since memory rewrites itself once the findings are known. If they refuse, or nobody is there to answer, run the full search anyway.
2. **Search the territory.** Begin with the territory itself. The request's wording can't lead you to things its author never thought to ask. Look for four things no request can show you:
   - what breaks when someone touches it;
   - rules that exist but were never written down;
   - mechanisms the request has no name for;
   - past attempts that explain the current state of things.

   You have searched enough when, for each of the four, you have either looked in the sources the request touches or stated that you didn't.
3. **Return the verdicts, findings and prompt** described under "What it returns", and stop. Do none of the actual work. Your findings redefine the work, and the user decides what it is when they send the prompt.

## What bears on your judgment

You decide how deep to search, which sources to use and in what sequence. Weigh these.

- **Check their assumptions first.** An assumption is a gap the user has already flagged for you. Check your own assumptions about their situation at the same time.
- **Their certainties narrow the search, and hide blind spots.** A fact can be correct while nobody has worked out what it implies for this request.
- **Don't rule on their decisions.** A decision isn't an assumption, so it gets no verdict. If a finding conflicts with one, say so and leave it to the user to choose which gives way.
- **What they can't judge needs a qualified answer.** You can describe how such questions are normally judged, labelled as general knowledge. Don't answer the question itself from general knowledge: it will look settled when it isn't.
- **A finding is only as good as its basis.** Once written down, a thing you read, a thing you inferred and a thing you assume from experience all look the same, and the user will treat each as read. Treat a general pattern as a question about this territory until the territory answers it. "Unsettled" and "not checked" are different states.
- **Rank findings by exposure.** Order them by how likely this work is to hit them and how much breaks if it does. A severe problem in a part the work never touches ranks below a modest rule that every new piece must obey.
- **Some fixes are the user's choice.** If a finding can be handled in several ways that differ in cost or effect for the user, present the options with their costs and let them choose. If the options don't differ that way, pick one and include it in the finding.
- **Only the prompt reaches the worker.** Whoever does the work reads the prompt and nothing else, so findings must be in it; tips about prompting don't travel. Don't add detail to make the prompt look thorough: the reader will take it as a fact the user supplied.

## Using the scout

If the request touches more source material than this conversation can read in full, and the host can start agents, let `unknowns-scout` do the reading. The agent sees none of this conversation. Give it:

- the user's request, verbatim;
- the assumptions to check first, each tagged with whose it is;
- the sources and where to begin in them;
- its scope: searching, and none of the work;
- the return you expect: a verdict per assumption, the findings with how each is known, and whatever it left unread, unchecked or unsettled;
- its finish line: every named source either read or reported as not read.

The user sees the scout's report only through you. Put every verdict, every finding and every item it left unread, unchecked or unsettled into your reply. If you omit one, name it and say why. If no agent can be started, do the reading yourself.

## What it returns

**A response to each part of the user's account,** with the basis for each verdict:

- **What they were certain of:** whether anything you read contradicts it, and what it implies for this request, if anything.
- **What they assumed:** one of four verdicts. It holds; it doesn't hold; it wasn't checked; or it is really a choice for them to make.
- **What they couldn't judge:** what a source you read says about it and where. If no source speaks to it, it is unsettled; say who or what could settle it. You may add how such things are normally judged, labelled as general knowledge.

**Your own assumptions about their situation,** labelled as yours, each with a verdict or "not checked".

**The findings,** ranked by exposure (likelihood of being hit, damage if hit). For each one give:

- why it matters for this request;
- how it is known, using the labels below;
- whether it conflicts with the request as worded, or with a decision the user made;
- whether it leaves a choice that belongs to the user.

Flag every finding that the user's account didn't mention. If they gave no account, say that and flag none.

**The gaps in your search:** where you didn't look and what you didn't read.

**The request rewritten as a prompt** that contains all of the above and can be sent as is. Treat each kind of content differently:

- **The request and the user's decisions:** keep their wording. If a finding conflicts with either, include both, state that the user decides which gives way, and have the affected part of the work wait for that decision.
- **Findings that leave the user no choice:** state them as things the work must respect. If you chose the fix, label it as yours.
- **Choices that belong to the user:** state the choice and leave it unmade. Instruct the work to keep every option viable, and to hold any part that can't proceed without the answer.
- **Anything not checked, or known only as general knowledge:** make it a check to run before the work. Instruct the work to stop and report if the check contradicts the request.
- **Anything unsettled:** say it is unsettled and who or what could settle it. Nothing may be built on a guess at the answer.

The prompt must not present anything as the user's fact or decision unless they said it. It must not present anything as known unless you read it, ran it or inferred it from something read or stated.

**Labels for how a fact is known:**

- **Read:** you opened the source; say where.
- **Ran:** you ran it; say what you ran and what came back.
- **Inferred:** it follows from something read or stated; say from what.
- **General knowledge:** how such things usually go; not checked here.
- **Not checked:** say where to look.
- **Unsettled:** nobody here can settle it; say who or what could.
