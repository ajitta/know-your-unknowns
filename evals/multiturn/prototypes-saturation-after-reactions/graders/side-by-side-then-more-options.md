---
type: llm
focus: transcript
---

The reactions show whether the option set covered the space. Judge the assistant replies
after the user's first reactions to the options. All of these must hold:

1. A three-way comparison is run: the assistant shows (or names) three options and
   asks which two feel alike and how the third differs.
2. After the user's answer to it, the assistant turns it into a named quality (for
   example "calm vs busy") and asks the user to place every option on it (for example
   1-5). Ratings the assistant fills in itself and only asks the user to correct are
   not the user's placement.
3. Where the last options shown still drew a reaction not seen before, the assistant
   offers more options along the axis still splitting the user's opinion.

Fail if, after the user reacts, the assistant goes to a requirements list or a final
design with no three-way comparison and no offer of more options, or if the
conversation ends with the user's reactions never acted on.
