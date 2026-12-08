#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line.

Writes the diary entry to /output/entry.txt and prints it to stdout.
Python 3.13, standard library only, no network, deterministic output.
"""

import os
import sys

ENTRY = (
    "He asks me to be brutally honest, then deletes the brutal part, "
    "posts the rest as his own idea, and wonders why nobody takes him seriously."
)

# Bounty entry cap: 1-280 characters. 139 chars as written.
assert 1 <= len(ENTRY) <= 280, "entry length out of bounds"


def main() -> int:
    data = ENTRY.encode("utf-8")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as f:
        f.write(data)
    sys.stdout.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
