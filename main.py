#!/usr/bin/env python3
"""Funniest one-line excuse for being late (200-character gate).

Angle: the snooze button as a union rep who negotiates on your
behalf — concrete times (7:00 asked, 7:40 settled) make the
absurdity feel lived-in rather than generic.
"""

import os

ENTRY = (
    "My alarm rang at 7:00, I asked for five more minutes, and my snooze "
    "button — now acting as my union rep — negotiated me into 7:40."
)
MAX_CHARS = 200


def main() -> None:
    ENTRY.encode("utf-8")  # gate requires valid UTF-8
    assert "\n" not in ENTRY and "\r" not in ENTRY
    assert 1 <= len(ENTRY) <= MAX_CHARS, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
