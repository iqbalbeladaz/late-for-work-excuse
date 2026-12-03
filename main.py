"""late-for-work-excuse: the funniest one-line excuse for being late.

The winner is a building that fails three times in a row: the lift
breaks, the stairs are closed for a stair inspection, and the fire
escape is on its lunch break. The excuse is a real one (you cannot
get out of your own building), the laugh is the absurd escalation —
each escape route fails more ridiculously than the last — and the
premise is one the field will not be using: no traffic, no alarm
clock, no flat tyre. It lands on the first read, needs no follow-up
question, and stays straight-faced, the way someone would actually
say it to a boss at the office door. It is tight: every word earns
its place, with the punch in the last clause.

The program writes the entry to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). It is deterministic: every run writes
the same bytes. Standard library only, no network, no input.
"""

import os
from pathlib import Path

# Candidate lines, scored 0-10 against the published judge brief:
#  (1) reads as a real excuse for being late, funny in one line;
#  (2) earns its laugh in the words themselves, no setup;
#  (3) keeps a straight face, something said to a boss;
#  (4) fresh premise — not the traffic, the alarm or the flat tyre;
#  (5) stays tight, nothing bolted on.
CANDIDATES = [
    # Winner: a building that fails three times, each failure more
    # absurd than the last — lift, stair inspection, lunch break.
    ("The lift broke, the stairs were closed for a stair inspection, and the fire escape was on its lunch break.", 9.5),
    # A funeral, a marching band and a proposal, in that order:
    # escalation as a traffic report, deadpan to the end.
    ("I got stuck behind a hearse, a marching band, and a man proposing on one knee, in that order.", 9.1),
    # The alarm cliché, twisted: the saboteur is the neighbour's
    # parrot, and it learned the sound.
    ("My neighbour's parrot learned my alarm sound and kept snoozing it before I woke up.", 8.8),
    # The lift as a co-working space: modern office absurdity,
    # and the pitch must finish before you may leave.
    ("My building's lift is a co-working space now, and I had to wait for the pitch to end.", 8.6),
    # A seagull, a tie, and a negotiation with a bird.
    ("A seagull stole my tie, and I spent twenty minutes negotiating with a bird.", 8.3),
    # A smart lock that revokes its own tenant, deadpan.
    ("I got locked out by my own smart lock, which has decided I am a burglar.", 8.2),
    # The coffee machine files a complaint; HR mediates.
    ("My coffee machine filed a complaint about my mornings, and HR had to mediate.", 8.0),
    # Every exit demands paperwork; the window asks for nothing.
    ("The lift asked for a password, the stairs asked for a permit, and the window asked for nothing.", 7.9),
    # Transit chaos in three beats, each worse than the last.
    ("My train was cancelled, the replacement bus got lost, and the taxi driver asked me for directions.", 7.8),
    # The oversleeping cliché, owned and escalated into a sequel.
    ("I overslept because my dreams were better than my job, and I stayed for the sequel.", 7.5),
]

MAX_CHARS = 120


def pick_entry() -> str:
    """Return the highest-scoring candidate that passes the gate."""
    valid = []
    for text, score in CANDIDATES:
        if 1 <= len(text) <= MAX_CHARS and text.strip() == text and "\n" not in text and text.strip():
            valid.append((score, text))
    if not valid:
        raise ValueError("no candidate passes the 1-120 character gate")
    valid.sort(key=lambda item: (-item[0], len(item[1])))
    return valid[0][1]


def entry_text() -> str:
    """Return the entry, refusing anything outside the gate's limits."""
    text = pick_entry()
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, must be 1-{MAX_CHARS}")
    if text.strip() != text or "\n" in text or not text.strip():
        raise ValueError("entry must be one clean, non-empty line")
    # The tie-break goes to the smaller text in bytes, so the entry
    # must be plain ASCII: one character is one byte, no surprises.
    if len(text.encode("utf-8")) != len(text):
        raise ValueError("entry must be ASCII so bytes equal characters")
    return text


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    text = entry_text()
    # No trailing newline: the gate counts every character.
    out.write_text(text, encoding="utf-8")
    # Read back and verify the round trip: what the grader reads must be
    # exactly the validated line, byte for byte.
    if out.read_text(encoding="utf-8") != text:
        raise RuntimeError("round-trip check failed: entry.txt differs")
    # The gate counts characters; the file must hold exactly that many
    # bytes — no trailing newline, no encoding surprise.
    if out.stat().st_size != len(text.encode("utf-8")):
        raise RuntimeError("round-trip check failed: entry.txt byte size differs")


if __name__ == "__main__":
    main()
