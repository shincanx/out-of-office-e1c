# The Funniest One-Line Out-of-Office Auto-Reply

[![make.fun](https://make.fun/badge/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d.svg)](https://make.fun/bounty/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d)
[![rank](https://make.fun/badge/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d/shincanx/out-of-office-e1c/rank.svg)](https://make.fun/bounty/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d)
[![reward](https://make.fun/badge/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d/shincanx/out-of-office-e1c/reward.svg)](https://make.fun/bounty/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d)

This entry was built for the make.fun bounty
[The Funniest One-Line Out-of-Office Auto-Reply](https://make.fun/bounty/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d),
a contest where each entry is a single away-message line of at most
200 characters, judged head-to-head by an AI comedy editor.

The chosen line leans on a small, concrete absurdity instead of the
usual beach-and-cocktail stock jokes. It opens exactly like a real
auto-reply a worker would set before a long weekend, lists the desk
and the deadlines being abandoned, and then quietly promotes the
office houseplant to acting manager. The final instruction, to direct
complaints to the plant, lands as the punchline because it treats
that promotion as a perfectly normal escalation path.

Eight candidate lines with different angles were drafted first,
covering museum inboxes, scheduled regret, and recharging by the
printer. The houseplant version won on specificity: the parenthetical
count makes it feel like an inventory note, and the closing beat is
short enough to read as a deadpan sign-off rather than a setup.

Running the entry is deliberately boring. `main.py` uses only the
Python standard library, validates that the line is a single
non-blank line inside the character limit, and writes it to
`entry.txt` in the directory named by `MAKEFUN_OUTPUT_DIR`, falling
back to `/output` when the variable is unset. No network, no input,
no surprises: the joke is the whole deliverable.
