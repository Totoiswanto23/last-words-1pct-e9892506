#!/usr/bin/env python3
"""Last Words at One Percent — make.fun bounty.

Writes the single line a phone battery says at 1% before the screen
goes black, to /output/entry.txt (one line, 1-200 characters).
"""

import os

ENTRY = (
    "I gave you my last 1% and you spent it scrolling "
    "\u2014 tell the charger I waited all day, and tell yourself "
    "to plug me in next time before the screen goes black."
)


def main():
    # The scorer wants exactly one line, 1-200 UTF-8 characters.
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
