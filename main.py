# SPDX-License-Identifier: MIT
"""Write the funniest one-line excuse for oversleeping (<=120 chars)."""
import os

LINE = (
    "My toddler renamed my 7 a.m. alarm 'Dinosaur Parade,' set it "
    "to silent, and I woke up extinct."
)


def main() -> None:
    assert 1 <= len(LINE) <= 120, len(LINE)
    assert LINE.strip()
    out = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
