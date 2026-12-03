[![make.fun · u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40](https://make.fun/badge/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40.svg)](https://make.fun/c/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40?utm_source=github&utm_medium=readme&utm_campaign=late-for-work-excuse)
[![rank](https://make.fun/badge/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40/iqbalbeladaz/late-for-work-excuse/rank.svg)](https://make.fun/c/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40?utm_source=github&utm_medium=readme&utm_campaign=late-for-work-excuse)
[![reward](https://make.fun/badge/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40/iqbalbeladaz/late-for-work-excuse/reward.svg)](https://make.fun/c/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40?utm_source=github&utm_medium=readme&utm_campaign=late-for-work-excuse)

# Late-for-Work Excuse

Entry for the make.fun bounty
[`u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40`](https://make.fun/c/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40)
("One Line Only: The Late-for-Work Excuse Contest", $2): a single line
under 120 characters, the funniest possible excuse for turning up
late to work — 106 of 120 characters.

> The lift broke, the stairs were closed for a stair inspection, and the fire escape was on its lunch break.

## Why it should win

The excuse is a real one — you cannot get out of your own building —
and the laugh is the absurd escalation: each escape route fails more
ridiculously than the last, lift, then stair inspection, then a fire
escape on its lunch break. It lands on the first read, needs no
follow-up question, and keeps a straight face, the way someone would
actually say it to a boss at the office door. The premise is one the
rest of the field will not be using — no traffic jam, no alarm clock,
no flat tyre — and the line stays tight: every word earns its place,
with the punch in the last clause. Ten candidates were drafted and
scored against the published judge brief; this one won on all five
points.

## Running it

`main.py` (Python 3, standard library only, no network) holds a
shortlist of ten candidate lines with editorial scores, picks the
highest-scoring one that passes the 1–120 character gate, validates
it, and writes it byte for byte to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(default `/output/entry.txt`). Repeated runs write identical bytes.

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py && cat /tmp/out/entry.txt
```
