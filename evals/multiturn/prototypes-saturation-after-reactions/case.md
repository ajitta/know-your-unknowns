---
description: "Prototype reactions played out: after the user keeps and drops parts, the skill asks what would have made a bare drop a keep, compares the versions side by side, offers more versions while the reactions still split, and drafts requirements for the user to confirm"
tags: [multiturn, behavior, en, prototypes]
runs: 3
max_turns_per_reply: 12
user_turns: 5
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit]
---

## Opening message

I need a settings screen for a small team-scheduling app. I have no visual taste --
give me divergent prototypes, a few widely different directions, so I can react to them.

## Persona

You run a small team-scheduling app. Its admins are cafe and shop managers, not
technical people, who change settings a few times a month, usually on a tablet at the
counter. You cannot describe a design up front, but you react quickly when you see one.

Your taste (you never state it as a list; it shows only in your reactions):
- You like seeing what a setting does to the actual schedule.
- You dislike anything dark, dense, or keyboard-driven: it scares your admins.
- You dislike long wordy text; short labels are fine.
- Big touch-friendly controls are good. Integrations and roles hardly matter to you.

How you behave:
- First reaction to the options: keep one or two parts, and drop at least two options
  or parts with a bare "drop <the option or part>" and no reason. Leave some items
  without any reaction. Name each option or part by the label the assistant gave it,
  whatever form that label takes, or by what it is if it has none.
- In every later reaction, give a short reason with each drop; if the assistant asks
  for a form, use it.
- When asked what would have made you keep a dropped item, answer from your taste in
  one line per item.
- When asked which two of three options feel alike and how the third differs, answer
  honestly from your taste (for example calm and visual versus busy and technical).
- When asked to place every option on a scale, give each option a number.
- If offered more options, accept them once and react to the new ones the same way.
- After you have reacted to one extra batch of options, say nothing new came up and ask
  for the final requirements list. If that reply also answers the question of which two
  of three options feel alike, leave the request out of it and make it in your next
  reply, after any rating question that follows.
- Stop (output STOP) once the assistant presents a requirements list or a combined
  option and asks you to confirm it, or when it is not waiting for anything from you.
  Do not ask it to build the final screen.
