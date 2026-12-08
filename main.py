#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You.

Writes the houseplant's one-line review of its caretaker to
/output/entry.txt — exactly one line, 163 characters.
"""

import os

LINE = "1 star. Watered me 3 times in 47 days, 40 minutes of sun a day, then asked why my leaves turned yellow — I'm a monstera, not a cactus, and I'm filing for adoption."


def main():
    if not 1 <= len(LINE) <= 199:
        raise ValueError(f"entry must be 1-199 characters, got {len(LINE)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
