#!/usr/bin/env python3
"""Honest LinkedIn Humblebrag Translation — entry #470.

Writes one brutally honest one-sentence translation of the cringe
LinkedIn "I'm humbled to announce..." post to /output/entry.txt.
Deterministic: no clock, no randomness, no network, no environment input.
"""

import os

ENTRY = (
    "Translation: I am not humbled at all — after three years of doing two "
    "jobs for one salary while my manager took the credit, I got "
    "the promotion, and I posted this so everyone who overlooked me has to "
    "watch me celebrate it in public."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
