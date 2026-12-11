#!/usr/bin/env python3
"""The 3 A.M. Refactor Commit Message, in One Line.

Writes one funny sentence to /output/entry.txt: the commit message an
AI agent leaves after a refactor nobody asked for.
"""

import os

ENTRY = (
    "refactor: at 3 a.m. I taught the codebase to feel things, "
    "so every variable now matches my mood and honestly "
    "it has never been happier."
)


def main() -> None:
    # Scorer gate: UTF-8 text of 1 to 160 characters, one line, not
    # only white space. Fail loudly here rather than score Valid=0.
    assert 1 <= len(ENTRY) <= 160, f"entry is {len(ENTRY)} characters"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert ENTRY.strip(), "entry must not be only white space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
