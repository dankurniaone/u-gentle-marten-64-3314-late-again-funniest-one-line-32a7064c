#!/usr/bin/env python3
"""Late Again: Funniest One-Line Excuse.

Writes one line to /output/entry.txt. The line is a straight-faced
excuse for being late to work, told to a boss: a goose takes over the
commute and the 8:30 meeting, and the only way through is to negotiate
with it until 9:05.
"""

import os

LINE = "A goose claimed the bike lane, the pavement, and my 8:30 meeting, and I negotiated with it until 9:05."


def main():
    assert 1 <= len(LINE) <= 159, f"line is {len(LINE)} chars, gate is 1-159"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote /output/entry.txt ({len(LINE)} chars)")


if __name__ == "__main__":
    main()
