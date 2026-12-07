#!/usr/bin/env python3
"""Entry for make.fun bounty "The GPS Has No Idea Where You Are".

Writes exactly one joke line — a single line of dialogue spoken by a GPS
unit to a driver who is completely lost — to /output/entry.txt.

Deterministic: no network, no randomness, no files read outside this repo.
The line is 113 characters, inside the 1-200 character gate, and the
tie-break favours smaller entries, so the line is kept short on purpose.
"""

import os

JOKE = (
    "Sari, you have passed the same warung 4 times in 12 minutes, "
    "and the owner is now waving you through like family."
)


def main() -> None:
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
