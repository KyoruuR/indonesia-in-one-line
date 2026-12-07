#!/usr/bin/env python3
"""Indonesia in One Line — entry for make.fun's 'Indonesia in One Line' bounty.

Writes one line (at most 280 characters) promoting Indonesia to the world
to /output/entry.txt, and prints it.
"""

LINE = (
    "Bromo's crater steams at sunrise, Komodo dragons patrol pink beaches, "
    "and a warung auntie piles your plate higher \u2014 Indonesia is "
    "seventeen thousand islands daring you to see them all."
)


import os


def main() -> None:
    assert 1 <= len(LINE) <= 280, "line must be 1-280 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
