#!/usr/bin/env python3
"""Out-of-Office One-Liner Showdown entry.

Writes one short out-of-office line to /output/entry.txt.
No network access, no model calls, fully deterministic:
the same single line is written on every run.
"""

import os

OPENING = "I'm recharging my human batteries \u2014 your email is safe in the queue, "
CLOSING = "and I'll answer with fresh eyes (and coffee) soon."

# The line is split into its two clauses: the opening sets the scene
# (recharging, email safe in the queue), the closing makes the promise
# (a fresh-eyed reply, fueled by coffee). Joined here into the one
# out-of-office line written to /output/entry.txt.
LINE = OPENING + CLOSING


def write_line(path: str = "/output/entry.txt") -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


def main() -> None:
    write_line()


if __name__ == "__main__":
    main()
