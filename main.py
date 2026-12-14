# SPDX-License-Identifier: MIT
"""Write the funniest one-line excuse for oversleeping (<=120 chars)."""
import os

# Why this line, after v1 ("Dinosaur Parade") ranked #103 of 4,322:
# the field is dense with alarms, blankets, cats and snooze buttons,
# so the excuse needs a wake-up call nobody else would claim.
# A garbage truck is perfect: it is loud, it is punctual to the
# minute, and half the street secretly sets its body clock by it.
# Six years of that routine makes the habit believable in one beat,
# and "6:12" is the kind of specific detail a vague excuse never has.
# The turn is modern and instantly understood: the truck went
# electric, so the noise that ran my mornings simply stopped.
# Revision notes: the draft apologised and explained ("Sorry I'm
# late... the new electric truck was silent") and ended flat.
# Cutting the apology, keeping the exact time, and ending on the
# image instead of the explanation gives the joke the last word:
# a garbage truck that tiptoes. Nothing after "tiptoed" can top it,
# so the line stops there, well inside the 120-character gate.
LINE = (
    "For six years the 6:12 garbage truck was my alarm; "
    "today it went electric and tiptoed."
)


def main() -> None:
    assert 1 <= len(LINE) <= 120, len(LINE)
    assert LINE.strip()
    out = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
