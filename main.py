#!/usr/bin/env python3
"""The Microwave's Best Excuse — make.fun entry (program/v1).

Writes exactly one line — the microwave's excuse — to /output/entry.txt.
Deterministic: the same line on every run.

The line (144 chars, 146 bytes, UTF-8, single sentence):
    I gave your pizza 60 spins and zero heat, then handed it a front-row
    seat to my existential crisis — at this point I'm a disco ball with
    a door.

Why this line: two beats (60 spins, zero heat) + a counted consequence
(60 spins of nothing) + a concrete absurd image (a disco ball with a
door), spoken in the microwave's own first-person voice, light enough
for a kitchen screen.
"""

import os

LINE = (
    "I gave your pizza 60 spins and zero heat, then handed it a "
    "front-row seat to my existential crisis \u2014 at this point "
    "I'm a disco ball with a door."
)


def main() -> None:
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    # No trailing newline: the file holds exactly the line, nothing else.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
