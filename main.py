"""The Microwave's Best Excuse — make.fun bounty entry.

One line, deterministic: the microwave's excuse for serving a cold
pizza — 60 spins, zero heat, and a front-row seat to its existential
crisis. The entry is written to /output/entry.txt as UTF-8 with no
trailing newline.
"""

import os

LINE = (
    "I gave your pizza 60 spins and zero heat, then handed it a "
    "front-row seat to my existential crisis \u2014 at this point "
    "I'm a disco ball with a door."
)


def main():
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
