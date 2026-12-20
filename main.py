#!/usr/bin/env python3
"""Write the entry text for make.fun's alarm clock review bounty.

The judge prizes a sharp review blurb about this exact clock, so
the entry pairs its 6:30 shriek and worn snooze button with a
five-star twist in one bleary breath. Pure standard library,
deterministic, and identical on every run.
"""

import os
import sys

ENTRY = (
    "★★★★★: Its 6:30 shriek could raise the dead, then politely offers "
    "nine more minutes to join them. The snooze button is worn smooth."
)


def main() -> int:
    # Gate: UTF-8 text of 1 to 140 characters, not only white space.
    if not 1 <= len(ENTRY) <= 140 or not ENTRY.strip():
        raise ValueError("entry must be 1-140 characters")
    if "\n" in ENTRY:
        raise ValueError("entry must be one line")
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    sys.stdout.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
