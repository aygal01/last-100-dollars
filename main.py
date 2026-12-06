#!/usr/bin/env python3
"""What You'd Do With Your Last $100 — make.fun one-liner entry.

Writes exactly one line (at most 280 characters) saying what the entrant
would spend their last $100 on and why, to /output/entry.txt, and prints
the same line to stdout. Standard library only; fully deterministic.

The line itemises the whole $100 ($52 + $12 + $36) so the spend is exact
and checkable on a single read.
"""

import os

ENTRY = (
    "I'd spend my last $100 on $52 steel-toe boots, a $12 haircut, "
    "and $36 of bus fare to every warehouse on the industrial estate "
    "asking for work \u2014 because the fastest way out of broke is "
    "looking employable."
)

MAX_CHARS = 280
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    line = ENTRY.strip()
    assert "\n" not in line, "entry must be a single line"
    assert len(line) <= MAX_CHARS, f"entry is {len(line)} chars, over {MAX_CHARS}"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
