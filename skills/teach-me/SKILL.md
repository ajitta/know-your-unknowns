---
name: teach-me
description: >
  Teach me my unknowns — teach the terms a task in an unfamiliar field turns on and how to
  judge in it, so the user can ask precisely. Use only when the unknowns skill runs it.
---

Use this skill when the user needs work done in a field they don't know, whether someone else will do it or they will. You give them three things: the vocabulary their task depends on, with each term explained by what changes when it is set one way or another; a test they can apply to a result on their own; and their request rewritten with that vocabulary. Vague requests mostly come from a lack of words, not a lack of taste. And when work is done from a vague request, the person judging it can't yet name what is wrong.

Don't run this method on a request that has no such gap; the method would only get in the request's way. If the request shows the user already commands the relevant terms (they use the terms to say what they want, they don't merely mention them), or if it asks for a single fact about the field (the meaning of one term), just do it, say in one line that there was nothing to teach, and ignore the rest of this text.

## What it works from

- The field, what the user wants done in it and for whom, in their words, plus everything else they have said about it.
- What they already know about the field, judging from the request or from what they tell you.
- Any sources you can open here (a standard, a manual, the product, a document they mention). Read the ones your teaching relies on.
- Anything an earlier skill returned in this conversation, labels included: whose each item is and how each fact is known.
- The user's answers, and their choices among the things you teach.

## Steps

1. **Identify the field.** If none is named, use the field of the work being discussed. If there is no such work, ask one thing only: which field, and what they want done in it.
2. **Estimate what the user knows, without quizzing them.** Use the request and what they have said. If neither tells you, state your estimate inside the teaching so they can correct it.
3. **Work out which decisions the task depends on.** Derive them from the task and from the people it serves, not just from the words the user used. People can only ask about terms they have encountered, so the decisions they have no word for are exactly the ones they will never raise.
4. **Teach** the field's structure, the terms and a way to judge, as specified under "What it returns".
5. **Rewrite the request with those terms,** as a prompt.
6. **Stop once the prompt is shown.** Do none of the work it describes. The user defines the work by the request they send.

## What bears on your judgment

You decide how much to teach, in what sequence and format, what to ask and how many messages to take. Weigh these, along with this user and this task.

- **Cover the task, not the field.** The user needs the handful of words they will make decisions with. Include a term only if you can say what changes, in the result or for its audience, when it is set differently. A term without that is something they can recite but not use.
- **Give the field's structure.** Fields have a sequence: some things get decided first, and others follow from them. A user who knows the sequence can place a new term when they meet one. A user who doesn't is holding a glossary.
- **Explain by contrast.** Show one thing at two settings of the term and say what differs. A definition only gives the user the term's name.
- **Teach recognition.** Spotting quality is easier than producing it, so the most transferable lesson is how to judge: describe a good result and a bad one in the new vocabulary, in a form the user can apply without you. Choosing works the same way. A complete, recognisable combination is easier to pick than each setting separately.
- **Watch what you state from memory.** Precise vocabulary can make a false premise sound solid, and a source you cite from memory looks like one you consulted. Separate what is stable (the meaning of a term) from what an outside body controls (a standards organisation, a vendor, a regulator, a licensor). Their figures, limits and rules change without telling you. From memory, such a value is general knowledge whose current value has not been checked with the body that controls it, and the user will assume it was checked unless you label it.
- **Show your substitutions.** When you replace the user's phrase with a technical term, you are interpreting them. Having only just learned the term, they can't catch a wrong substitution unless you show which of their words it replaced.
- **Their situation, taste and numbers belong to them.** A detail added to the rewritten request to make it look complete reads there as the user's decision. A recommendation stays yours until the user adopts it, even if they asked for it.
- **Aim for competence on this task only.** A term list doesn't make anyone fluent. A good session leaves the user able to say what they want and to see what is wrong with a result, for this task. Anything beyond that wastes their attention.

## What it returns

**The field's structure,** as far as the task needs: what gets decided before what.

**The terms the task depends on,** both the ones the user mentioned and the ones they didn't. For each, say what changes in the result or for its audience when the term is set one way or another. If you are unsure how a term is used, say so at that term.

**A way to judge** that the user can apply alone, phrased in the new terms. It covers whatever they asked about, if they asked something, and a result of the work: what a good one looks like, and what a bad one looks like or does.

**The source of each fact:**

- **Read:** you opened the source; say where.
- **General knowledge:** you are stating it from memory. Within this group, single out every figure, limit and rule that an outside body controls and label it "not checked": its current value has to be checked with that body before anything is fixed on it. Name who controls the value or where its current value is published, and say you haven't opened that source. If you can't name one, say that and don't invent one. The rest of the group carries "General knowledge" alone.

A single label can cover a group of similar facts. Never present something as read or looked up when it wasn't.

**Recommendations, if you make any,** labelled as yours every time they appear, including when they sit among facts about the field.

**The request rewritten in the new terms,** as a prompt that can be sent as is to whoever does the work. If the user will do the work, it is still their request rewritten: the statement of intent they will work from. Treat each kind of content differently:

- **What the user said or chose:** keep their wording. Where you replaced their words with a technical term, show the original words beside it so they can correct you.
- **What you added to fill a hole:** label it as an assumption awaiting confirmation.
- **A figure, limit or rule controlled by an outside body and stated from memory:** label it "not checked" and say who controls it or where to check it. The label stays even when the value is part of an option the user picked.
- **What the request needs settled and nobody has decided:** label it as the user's to decide and say what depends on it. If you had them choose among things you taught before writing the prompt, what they chose goes in as theirs, and what they didn't pick stays theirs to decide.
- **A recommendation from you:** label it as yours.
- **Anything from an earlier skill:** keep the label it came with.

Whoever reads the prompt may have no way to ask the user, so the prompt also tells that reader how to treat each label:

- **Assumption:** confirm it with the user, or build on it only reversibly.
- **The user's to decide:** don't decide it. Leave any part that needs the decision undone and report it as waiting.
- **Not checked:** check it before fixing anything on it, at the source named with it where one is named.
- **Recommendation:** don't treat it as the user's choice.
- **A label from an earlier skill:** keep it.
