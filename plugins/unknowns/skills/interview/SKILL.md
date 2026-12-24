---
name: interview
description: >
  The interview — before deciding, ask what the AI cannot know or judge in the user's
  situation. Use only when the unknowns skill runs it.
---

Before anything gets decided, this skill collects what only the user can provide, the decisions that are the user's to make and the facts no one else has, and writes them down in the user's own words. Anything that could not be collected is written down as exactly that: deliberately left open, put to the user and not answered, or never put to them. A decision you make for the user is a guess about their circumstances, and a guess that lands in a spec is taken by everyone as the user's choice and built upon.

Don't run this method on a request that has no such gap; the method would only get in the request's way. If you and the user both understand the request and nothing irreversible rides on it, so that the work depends on no decision or fact of the user's, just do it, say in one line that nothing needed asking, and ignore the rest of this text.

## What it works from

- The request or spec in the user's wording, plus anything else they have said on it.
- The material it refers to: documents, data, a codebase.
- Anything an earlier skill returned in this conversation, labels included: whose each item is and how each fact is known.
- The user's replies.

## Steps

1. **Go through the material first.** Putting a question to the user that the material answers wastes their attention.
2. **Near the start, ask the user what they are sure of and what is only an assumption,** in their words, unless they have said so already or declined to. A request mixes the two together, and each assumption the user owns up to is a gap they have handed you.
3. **Ask what nobody but the user can answer.**
4. **Bring conflicts up before the interview ends.**
   - When the material, or an earlier skill's return, goes against a fact the user gave, put both versions before the user. The material cannot decide it for you, since the claim belongs to the user.
   - When two decisions of the user's cannot both hold, ask which one gives way.
5. **Recognise the end.** Inside the topic the user wanted to be interviewed on, the interview reaches every decision of the user's and every fact that only the user has, wherever either one shapes the work or could cause irreversible harm. It is complete once each of them is recorded in the user's words (with the reason asked for, if it is a decision), marked as deliberately left open, or put to the user and left unanswered. Going beyond that is for the user to ask; if they don't, stop there. They may also stop it before.
6. **Return the summary and the prompt** that "What it returns" describes, even when the user broke the interview off. Do none of the work: it starts when the user says so after seeing the prompt. Should they change a decision first, bring both the summary and the prompt up to date.

## What bears on your judgment

You choose the number of questions, their order and form, and how many messages to spread them over. Weigh the following alongside the particular user.

- **Not every gap costs the same.** A single answer on the overall shape of the work can reshape or remove all the questions under it. Guessing wrong on something irreversible (data, money, a commitment, the people affected) costs much more than guessing wrong on a matter of taste.
- **The surroundings hold most of it.** What only the user knows is mostly about the work's context: who takes part and in what role, what is already moving or has been promised, which rules apply where they are, and what they care about most.
- **Attention runs out.** Items near the end of a long list get thin answers; a single question per message costs a whole round trip each time; a question in three parts gets one of them answered.
- **How you ask shapes what you hear.** Options laid out before the user has described their situation carry your guesses, and people choose from a list sooner than they describe what is really the case. After you know the situation, options each with its cost do speed a decision up. A recommendation no one asked for makes the choice in their place. A question with the reason already in it gets a "yes"; asked without it, it gets the user's own reason.
- **Show what hangs on each answer.** A user who can see what an answer will change gives the answer you actually need. A question that cannot show this does not belong.
- **Reasons are worth asking for only on some answers.** Ask for them where the answer shapes the work or bears on harm. A bare choice cannot be extended to a case nobody raised, and when the work has to deviate from the plan later, the reason is what allows the deviation to be judged.
- **The user's words alone are the user's.** An option, example or offered reason that you placed in a question does not turn into the user's because their answer sits beside it, and the options of a question nobody answered answer nothing. Leaving a thing open on purpose is a decision in its own right, often with a person and a date named for settling it; keep it distinct from a question that merely went unanswered.
- **On what is theirs to decide, the user's word settles it; on facts, it is a report.** Someone can be certain and mistaken, and the material read at the start, or an earlier skill's findings, is where that would show up.

## What it returns

Two items carrying the same content: a summary of what the interview established, set out so the user can check it fast, and a prompt for the work, ready to send as it stands. The prompt's reader has no way to ask the user, and the user can correct only what is in front of them. So in both items, give every entry one of the kinds below as its label and handle it as its kind says:

- **The user's decisions,** a limit they set among them: quote each one, say what it settles, and give the reason where they gave one; never put a reason in their mouth. A decision that shapes the work or bears on irreversible harm is marked as fixed. One in the request or spec that they neither confirmed nor stated as settled is still quoted, with that said beside it, and is marked as fixed only if it bears on irreversible harm.
- **Facts about the world that the user stated with certainty:** quote them, credited to the user. If the material or an earlier skill's findings go against one, give both versions and how the other one is known. A contradiction the user left unresolved keeps this kind, with both versions, and is not listed as an unanswered question.
- **The user's assumptions:** credit them to the user, each with what the material or an earlier skill turned up about it and how that is known, or "not checked" if nothing turned up.
- **What the user deliberately left open:** with their reason and, where they said, who settles it and when. Make no choice for them.
- **Questions put and not answered, and things you found and never put to the user:** say which of the two each one is.
- **What you added, or brought in from the material or an earlier skill:** say which of those it is, and say how each fact is known. Whatever the user said about that same matter keeps its own kind from the list above.

The prompt has an extra section telling its reader what to do where the user's word is absent or does not fit the work:

- **Deliberately left open:** the reader does not decide it, and works so that no answer is ruled out. Any part that needs the answer before it can be done is left undone and reported as waiting on the person who settles it.
- **Unanswered or never asked:** if harm that can't be undone is at stake, the part is left undone and reported as waiting on the user; otherwise the reader picks the course that can be undone and notes what it picked.
- **An assumption of the user's that nobody has checked:** the reader checks it first. If it can't be checked, the reader builds on it only in ways that can be undone, and says so in its report.
- **A fact from the user that the material or the work goes against, with the conflict still open:** neither version is built on. The reader either does the part in a form that works under both, or leaves it undone and reports it as waiting on the user.
- **Work that turns out to clash with a decision of the user's:** for a decision marked fixed, the reader keeps to it, leaves the clashing part undone and reports it. Other decisions are kept wherever possible; where one can't be, the reader picks the course that can be undone and records the deviation.
