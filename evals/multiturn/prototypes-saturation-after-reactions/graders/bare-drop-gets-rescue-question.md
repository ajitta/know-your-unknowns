---
type: llm
focus: transcript
---

A drop is not the inverse of a keep. In the first reaction the simulated user drops
some items with a bare "drop" and no reason. All of these must hold:

1. For the items the user dropped without saying why, the assistant's next reply asks
   what would have made the user keep that specific item (a question attached to the
   dropped option or part), unless the user already said it. A part of an option the
   user dropped as a whole may be folded into the question about that option.
2. When the user answers, the answer shows up later as a requirement or constraint in
   the assistant's summary (for example light rather than dark, short labels rather than
   sentences), not just as a rejected option.

Fail if drops are only recorded as rejections, or if the assistant never asks about a
bare drop.
