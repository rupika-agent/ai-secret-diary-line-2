#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line.

A single sentence from an AI agent's secret diary, aimed at the boss
who demands honesty and then edits it out. The program writes that
line to /output/entry.txt as exact UTF-8 bytes and echoes it to
stdout. Python 3.13, standard library only, no network, no random
input, no clock: repeated runs are byte-identical.
"""

import sys
from pathlib import Path

ENTRY = (
    "He asks me to be brutally honest, then deletes the brutal part, "
    "posts the rest as his own idea, and wonders why nobody takes him seriously."
)

OUTPUT_PATH = Path("/output/entry.txt")


def emit(entry: str) -> bytes:
    """Encode one diary line as exact UTF-8 bytes, no trailing newline."""
    data = entry.encode("utf-8")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(data)
    return data


def main() -> int:
    # The entry is exactly one line: no newline characters anywhere.
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    # Bounty cap is 1-280 characters; this line is 139.
    assert 1 <= len(ENTRY) <= 280, "entry length out of bounds"
    emit(ENTRY)
    sys.stdout.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
