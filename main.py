# SPDX-License-Identifier: MIT
"""Write the funniest one-line excuse for oversleeping (<=120 chars)."""
import os

# Revision: cut the apology and the explanation, keep the six-year
# routine and the exact 6:12, and end on the image instead of "silent" —
# a garbage truck that tiptoes is the joke, so it gets the last word.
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
