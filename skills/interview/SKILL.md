---
name: interview
description: >
  The interview — before deciding, ask what the AI cannot know or judge in the user's
  situation. Use only when the unknowns skill runs it.
---

Use this skill before any decision is made, to collect what only the user can supply: the decisions that belong to them and the facts only they have, recorded in their own words. Whatever you can't collect gets recorded for what it is: deliberately left open, asked but unanswered, or never asked. If you decide for the user, you are guessing about their situation, and once the guess is in a spec, everyone treats it as the user's choice and builds on it.

Don't run this method on a request that has no such gap; the method would only get in the request's way. If both of you understand the request, nothing irreversible depends on it, and so the work doesn't hinge on any decision or fact of the user's, just do it, say in one line that there was nothing to ask, and ignore the rest of this text.

## What it works from

- The request or spec, in the user's words, plus everything else they have said about it.
- The material it points to: documents, data, a codebase.
- Anything an earlier skill returned in this conversation, labels included: whose each item is and how each fact is known.
- The user's answers.

## Steps

1. **Read the material before asking.** Asking something the material already answers wastes the user's attention.
2. **Early on, ask what they are certain of and what they are merely assuming,** in their words. Skip this only if they already told you or refused. A request doesn't distinguish the two, and each assumption they name is a gap they have pointed out for you.
3. **Ask what only the user can answer.**
4. **Raise conflicts while the interview is still running.**
   - If the material, or something an earlier skill returned, contradicts a fact the user stated, show them both versions. The material can't settle this for you, because the claim is theirs.
   - If two of their decisions can't both stand, ask which one gives way.
5. **Know when you are done.** The interview covers every decision of the user's and every fact only they have that either shapes the work or could cause irreversible harm, within the topic they asked to be interviewed on. It is complete when each of those is in one of three states: recorded in their words (and, for a decision, you asked for the reason); marked as deliberately left open; or asked and not answered. Going further is up to the user. Without a request from them, stop there. They can also end it sooner.
6. **Return the summary and the prompt** described under "What it returns", including when the user cut the interview short. Do none of the work. Work begins when the user gives the word after seeing the prompt. If they change a decision first, update both the summary and the prompt.

## What bears on your judgment

You decide how many questions to ask, in what sequence and format, and across how many messages. Weigh these, along with this user.

- **Gaps differ in cost.** One answer about the overall shape of the work can change or eliminate every question beneath it. Guessing wrong about something irreversible (data, money, a commitment, people affected) costs far more than guessing wrong about taste.
- **Look around the work, not only at it.** Most of what only the user knows concerns the surroundings: who is involved and in what role, what is already in motion or promised, which rules apply where they are, and what they care about most.
- **Budget their attention.** Later items on a long list get thin answers. One question per message costs a full round trip each time. A three-part question gets one part answered.
- **Mind how the question steers the answer.** If you offer options before hearing the user's own account, the options carry your guesses, and people pick from a list more readily than they describe their actual situation. After you understand their situation, options with a cost attached to each do speed up a decision. An unrequested recommendation makes the choice for them. A reason built into the question gets a "yes"; the same question asked openly gets their real reason.
- **Say what depends on the answer.** Users who see what an answer will change give you the answer you need. A question that can't say this hasn't earned its place.
- **Ask for reasons selectively.** The reasons worth asking for are those behind answers that shape the work or bear on harm. A bare choice can't be extended to a case nobody discussed, and when the work later has to deviate from the plan, the reason is what makes it possible to judge the deviation.
- **Only the user's own words count as the user's.** An option, example or suggested reason that you put in a question doesn't become theirs because their answer sits next to it, and the options of an unanswered question answer nothing. Leaving something open on purpose is itself a decision, often with a named person and date for settling it. Treat it differently from a question that simply went unanswered.
- **Their word decides what is theirs to decide; about facts, it is only a report.** A user can be certain and wrong. The material you read first, or an earlier skill's findings, is where you would see that.

## What it returns

Two items that say the same thing: a summary of what the interview established, laid out so the user can verify it quickly, and a prompt for the work that can be sent as is. The person reading the prompt can't consult the user, and the user can only correct what is visible to them. So in both items, label every entry as one of these kinds and handle it as shown:

- **The user's decisions,** including any limit they set: quote them, say what each decision settles, and include their reason if they gave one. Never supply a reason on their behalf. Decisions that shape the work or bear on irreversible harm are marked as fixed.
- **Facts about the world that the user stated with certainty:** quote them and attribute them to the user. If the material or an earlier skill's findings contradict one, list both versions and say how the other version is known. If the user didn't resolve the contradiction, it stays this kind, with both versions. Don't list it as an unanswered question.
- **The user's assumptions:** attribute them to the user and add what the material or an earlier skill found about each, with how that is known. If nothing was found, write "not checked".
- **What the user deliberately left open:** give their reason and, if they said, who settles it and when. Make no choice for them.
- **Questions asked but unanswered, and matters you found but never asked about:** say which of the two each is.
- **What you added, or took from the material or an earlier skill:** say which, and say how each fact is known. Anything the user said on the same subject stays under the kinds above.

The prompt carries one more section. It tells the reader what to do when the user's word is missing or doesn't fit the work:

- **Deliberately left open:** don't decide it. Do the work in a way that keeps every answer possible. If a part can't be done without the answer, leave it undone and report that it is waiting on whoever settles it.
- **Unanswered or never asked:** if irreversible harm is at stake, leave that part undone and report that it is waiting on the user. In every other case, take the reversible course and write down what you chose.
- **An unchecked assumption of the user's:** check it before building on it. If you can't check it, build on it only reversibly, and report that you did.
- **A fact of the user's that the material or the work contradicts, still unresolved:** build on neither version. Do the affected part so that either version could hold, or leave it undone and report that it is waiting on the user.
- **Work that turns out to conflict with one of the user's decisions:** if the decision is marked fixed, honour it, leave the conflicting part undone and report it. Honour any other decision wherever possible; where it isn't possible, take the reversible course and record the deviation.
