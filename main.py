#!/usr/bin/env python3
"""The Alarm Clock's Funniest Excuse — make.fun entry.

Writes one line — the excuse an alarm clock gives its owner for
failing to wake them — to /output/entry.txt (no trailing newline).
"""

import os

# The excuse itself, spoken by the clock.
ENTRY = "I rang right on time — for your 7am meeting in 1997. Blame the century setting."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
