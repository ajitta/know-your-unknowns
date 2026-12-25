---
name: blindspot
description: >
  Blind-spot pass — before work on a plan or system, find what neither the user nor the AI
  knows about its territory. Use only on "blind spot pass" or when the unknowns skill runs
  it.
---

Run this ahead of the work, so the questions the user never thought to ask come up now and not in the middle of the job. You report what turned up, label the basis of each item, and rewrite the user's request as a prompt with all of it built in. An unknown that nobody suspects cannot be listed by anybody, which is why a request looks finished when read by itself; its holes appear only against the ground the work will cover, meaning the documents, rules, people, data or code it involves.

Don't run this method on a request that has no such gap; the method would only get in the request's way. If the request needs nothing beyond what it already says (sorting a line, fixing a word), carry it out, note in one line that no territory needed searching, and ignore the rest of this text.

## What it works from

- What the user asked, as they put it, with anything further they have said on the matter.
- The material the request reaches. Read as much of it as is open to you.
- Anything an earlier skill returned in this conversation, labels included: whose each item is and how each fact is known.
- The user's own statement of what they know for sure, what they are only assuming and what is beyond their judgment (step 1).

## Steps

1. **The user's account comes first.** Before you search or reveal anything you found, invite them to say, in their words, which points they are sure of, which they are only assuming, and which they cannot judge. Skip this only when they have said so already or have refused. It matters for two reasons: a brief request gives no sign of which pieces were confirmed and which were guessed, and only an account taken beforehand can later reveal which findings surprised them, since people misremember what they knew once they have seen the answer. When they refuse, or nobody is around to reply, carry out the complete search anyway.
2. **Explore the ground.** Begin with the ground the work covers, since the request's own phrasing cannot steer you towards what its writer never imagined. Hunt for the four kinds of thing that never appear in a request:
   - what gives way once it is touched;
   - unwritten rules that are nonetheless in force;
   - machinery the request lacks a word for;
   - prior attempts that account for how matters now stand.

   You may stop once every one of the four has either been looked for in the material the request reaches or been named as not looked for.
3. **Deliver the verdicts, findings and prompt** that "What it returns" lays out, and go no further. The job itself stays untouched, because your findings alter what that job is, and sending the prompt is how the user decides.

## What bears on your judgment

Depth, choice of material and its order are up to you. Weigh the following.

- **Test their assumptions before anything else.** An assumption is a weak point the user has flagged on your behalf. Test the assumptions you yourself hold about their circumstances at the same time.
- **What they are sure of both focuses the search and conceals blind spots.** A true fact can still carry consequences for this request that no one has traced.
- **Leave their decisions unjudged.** Decisions are not assumptions, so none receives a verdict. Point out where a finding clashes with one and let the user pick what gives.
- **Where they cannot judge, the answer is a qualified one.** You may explain how questions like it are commonly weighed, labelled as general knowledge; do not resolve the question itself that way, or it will appear resolved when it is open.
- **A finding is only as good as its basis.** On the page, what you read, what you reasoned out and what you expect from past experience are indistinguishable, and the user will assume each was read. Until this territory confirms a general pattern, treat the pattern as an open question about it. "Unsettled" and "not checked" name two separate states.
- **Sort findings by exposure.** Put first those this work is most likely to run into and that cause the most damage when it does. A serious flaw somewhere the work never goes sits below a minor rule each new addition must follow.
- **Certain fixes are for the user to choose.** Where a finding admits several remedies whose cost or effect on the user differs, lay them out with what each costs and leave the choice to the user. Where the remedies are alike in that respect, pick one and fold it into the finding.
- **Whoever does the work sees the prompt alone.** Findings that stay outside it are lost, and advice on writing prompts does not reach that reader. Do not pad the prompt to seem exhaustive, since its reader will treat any detail as something the user stated.

## Using the scout

Where the request reaches more material than this conversation can take in completely, and the host is able to start agents, give the reading to `unknowns-scout`. The agent sees none of this conversation. Give it:

- the request exactly as written;
- which assumptions to test first, each tagged with whose it is;
- the sources, and the point in each to start from;
- its remit: searching only, with the work left alone;
- the expected report: a verdict on each assumption, its findings each with how it is known, and all it left unread, unchecked or unsettled;
- its stopping point: each named source read, or reported as not read.

The user sees the scout's report only through you. Bring each verdict and each finding into your answer, together with everything it left unread, unchecked or unsettled; anything you drop, name and explain. If no agent can be started, do the reading yourself.

## What it returns

**A reply to every part of the user's account,** with the grounds for each verdict:

- **Points they were sure of:** whether your reading contradicts any of them, and what each implies here, if it implies anything.
- **Points they assumed:** one verdict of four. It holds, it fails, it went unchecked, or it turns out to be a choice that is theirs.
- **Points beyond their judgment:** what material you read says on the point and where it says it. With no material on it, the point is unsettled; name who or what might settle it. You may add the usual way of judging such a point, labelled as general knowledge.

**The assumptions you held about their circumstances,** labelled as yours, each given a verdict or "not checked".

**The findings,** sorted by exposure (how likely to be hit, how bad if hit). Every one of them states:

- what it means for this request;
- its basis, using the labels below;
- whether it clashes with the request as phrased or with one of the user's decisions;
- whether it leaves a choice that belongs to the user.

Flag every finding missing from the user's account. When there was no account, say so and flag none.

**The gaps in your search:** where you never looked and what you left unread.

**The request rewritten as a prompt** that carries everything above and is ready to send unchanged. It speaks in the user's voice, so it says at the top which words and decisions are the user's and that all the rest, its holds and checks included, came from this pass. Treat its contents by kind:

- **The request itself and the user's decisions:** worded as the user worded them. When a finding clashes with either, include both, state that the user chooses which gives, and have the affected part of the work hold until they do.
- **Findings with no choice in them for the user:** written as constraints the work must observe; a remedy you picked carries the label yours.
- **Choices belonging to the user:** posed and left unmade, with the work told to keep every option open and to hold back any part that cannot go on without the answer.
- **What is not checked or rests on general knowledge alone:** turned into a check that runs before the work, with the work told to halt and report if the check contradicts the request.
- **What is unsettled:** named as unsettled, with who or what might settle it; nothing is to rest on a guessed answer.

The prompt calls nothing the user's fact or decision that the user did not say, and calls nothing known that you did not read, run, or infer from something read or stated.

**Labels for how a fact is known:**

- **Read:** you opened the source; say where.
- **Ran:** you ran it; say what you ran and what came back.
- **Inferred:** it follows from something read or stated; say from what.
- **General knowledge:** how such things usually go; not checked here.
- **Not checked:** say where to look.
- **Unsettled:** nobody here can settle it; say who or what could.
