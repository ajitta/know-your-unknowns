---
name: deviation-log
description: >
  Deviation log — record where the work left its plan: what was found, what the work now
  does and why. Use only on "deviation log" or when the unknowns skill runs it.
---

Use this skill to keep a deviation record the user can open afterwards. Each time the work hits something the plan didn't anticipate, the record states what turned up, what the plan said, what the work does now and why. Work naturally steers around the unexpected, and the detour is invisible in the finished result. If nothing is written down, the user finds out when something that depended on the original plan breaks.

Don't run this method on a request that has no such gap; the method would only get in the request's way. If nothing that was found or done differs from the plan (a wording fix, a step done as written), just fold it into the work, say in one line that nothing deviated from the plan, and ignore the rest of this text. If the skill is called before the work starts, when there is nothing to record yet, it applies to that work from then on: record each deviation as it comes up.

## What it works from

- The plan, whether a document or an agreement made in this conversation.
- The work in its current state.
- What was found: something the user reported, a finding, the result of a check.
- The existing record, if there is one.
- Anything an earlier skill returned in this conversation, labels included: whose each item is and how each fact is known.

Read each of the first three from its file when you can reach it. If the user names nothing specific, cover the deviations in this conversation's work that aren't yet in any record. If there are none, say so in your reply.

## Steps

1. **Go through what was found or done and decide, item by item, whether it is a deviation.** These count:
   - anything that alters the deliverable, what other people see or were promised, data or money, or who is affected;
   - a fact that turned out different from the plan's assumption;
   - a planned step that was skipped or produced nothing;
   - a workaround;
   - a new dependency or commitment.

   These don't count: wording, formatting, and the result of a check the plan called for, unless that result contradicts an assumption in the plan.
2. **Trace what else in the plan depended on it.** Plans reuse their facts, and decisions and done criteria get built on them. If you record a deviation only at the spot where you met it, every other spot keeps following the old plan. Look for the same fact used elsewhere, a decision or done criterion that is no longer valid, and commitments made to others on the old basis.
3. **Either choose a course or hold for the user.**
   - Some things belong to the user: the outcome they want, promises made to other people, money, the people affected, and any decision they personally made, on any subject. When a deviation touches one of these, make no decision on their behalf and leave their decision intact. The part of the work that conflicts with it, or needs their answer, waits. Continue with everything that doesn't.
   - Every other deviation is yours to handle. That covers deviations from something the plan merely assumed and from choices you made yourself. Pick the course that commits the user to the least and is reversible, and label it as yours.
   - Never announce, send or publish anything to other people on your own initiative. Something sent in the user's name can't be recalled.
4. **Write a dated entry** in the record.
5. **Update the plan to match the record, and change nothing else in it.** Do this only when the plan is a document you are able to edit. Label each edit as yours or as waiting on the user. An edit that isn't a deviation from anything gets a one-line note in the record in place of an entry.
6. **Reply** with the record's location and the entries, ordered as specified under "What it returns".
7. **Continue or stop according to what the user asked for.** If they asked for the work to go on, it goes on along the recorded course, and you add an entry for each further deviation when it occurs. If they asked only for the record, stop.

## What bears on your judgment

You decide where the record is kept and how an entry is formatted. Weigh these, along with this work.

- **Record and keep going.** Halting at every surprise costs the user one turn per surprise. Carrying on without a word means they never learn that something changed. Writing it down and continuing avoids both costs.
- **Treat your own reasons as hypotheses.** People and models produce smooth explanations that omit what really drove a choice. So separate the verifiable half of an entry (what was found, what the plan said, what the work does now) from the unverifiable half (why, and what else you considered). If the two halves conflict, the state of the work is the truth.
- **Record the losing alternatives.** A choice can only be challenged by comparing it with the options it beat and the reason each one lost. If nobody wrote those down, supply the ones you can identify, explain why each loses in this case, and label them "inferred".
- **Keep the record and the plan consistent.** No edit to the plan may go unrecorded. A plan that was edited in place without a record entry has either erased what it used to say or gained something nobody watched arrive. An entry without a matching edit leaves the plan pointing in the old direction. The record must preserve what the plan said before, which is also what makes your choices reversible.
- **Label your choices, and don't reset the user's targets.** Read later inside the plan, an unlabelled choice of yours looks like the user's decision. If a done criterion, figure or date has become unreachable, only the user can replace it. A replacement that you write into the plan is a proposal pending their approval.
- **Put the record where it will be found.** A record nobody can locate doesn't get read. Use a file the user specifies, a record the work already maintains, or a new file next to the plan, and report the location in your reply. Entries that live only in a reply disappear with the conversation. Keep the record separate from the plan, in a file of its own or in a section of the plan's file reserved for it, so the two can be compared.

## What it returns

**The record,** in a file the user can open afterwards. If you can't write a file, put the entries in your reply in ready-to-save form and add a line saying they couldn't be written. The record contains:

- one dated entry per deviation;
- separately from the entries, a one-line note for each edit to the plan that isn't a deviation from anything. If there is no record, put that note in your reply.

**Each entry** has two halves. The layout below is a suggestion. Whatever layout you use, every entry must contain all six items and must keep the two halves separate. If a done criterion, figure or date can no longer be met, the entry has to say so.

```
## <date> — <the deviation in a few words>

Verifiable against the work:
- Found: quote the report and name who made it, or describe what you read and where.
- Plan said: quote the plan and say whose that part was (the user's decision, the user's
  assumption, something the user left open, your own choice). Or state that the plan
  didn't cover it.
- Also affected: the same fact used elsewhere in the plan, a decision or done criterion
  that is no longer valid, a commitment made to others.
- Work now does: the course taken, labelled as yours if you chose it. Or state that the
  matter is waiting on the user, and what the work does in the meantime.

Your account (not verifiable):
- Why this course, and the alternatives considered, each with the reason it lost.
  Label any alternative nobody recorded as inferred.
- The part of this choice that is a guess about something only the user can judge, and
  where it would become visible if the guess is wrong.
```

**The plan,** edited to match the record. Every edit to it must be traceable in the record, either under the deviation that caused it or as a one-line note. Neither the plan nor the record may present anything as the user's decision that they didn't make. If you can't edit the plan (it was agreed in conversation, or someone else holds it), list the needed edits in the record and don't edit some other document as a substitute.

**The reply:** the record's location, followed by the entries in this sequence:

1. entries waiting on the user;
2. entries where your chosen course affects what other people see or were promised, data or money, or who is affected;
3. all remaining entries, one line each.

The skill has returned once the record is written and the reply gives its location. If there was nothing to record, it has returned once the reply says that and says where the record will be kept.
