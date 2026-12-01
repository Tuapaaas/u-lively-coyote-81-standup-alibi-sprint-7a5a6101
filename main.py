#!/usr/bin/env python3
"""Standup Alibi Sprint entry.

Writes one funny one-line excuse for missing the morning standup
to /output/entry.txt. Deterministic: no clock, no environment,
no randomness, no network. Gate: 1-180 UTF-8 characters.
"""

import os

LINE = "My smart speaker heard 'standup' and launched a workout, so I've been doing squats since 9am instead of giving my update."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
