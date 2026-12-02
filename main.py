#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope — make.fun entry.

Writes a single one-line programmer horoscope to /output/entry.txt.
Only the standard library is used; the output is deterministic.
"""

import os

HOROSCOPE = (
    "Mercury enters your on-call rotation this week: the pager stays "
    "silent, your deploy passes on the first try, and your team assumes "
    "you faked the logs."
)


def main() -> None:
    text = HOROSCOPE.strip()
    if not 1 <= len(text) <= 159:
        raise SystemExit(f"entry must be 1-159 characters, got {len(text)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
