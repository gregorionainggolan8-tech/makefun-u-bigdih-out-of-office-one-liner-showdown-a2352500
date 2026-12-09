#!/usr/bin/env python3
"""Out-of-Office One-Liner Showdown entry.

Writes one short out-of-office line to /output/entry.txt.
No network access, no model calls, fully deterministic:
the same single line is written on every run.
"""

import os

LINE = (
    "I'm recharging my human batteries \u2014 your email is safe in the queue, "
    "and I'll answer with fresh eyes (and coffee) soon."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
