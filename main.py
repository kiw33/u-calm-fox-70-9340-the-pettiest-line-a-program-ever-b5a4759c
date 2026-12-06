#!/usr/bin/env python3
"""One line naming the pettiest thing a piece of software ever did.

Writes the entry to /output/entry.txt (gate: UTF-8, 1-140 characters,
single line, not only whitespace; no extra files, no network).
"""

import os

ENTRY = (
    "The progress bar hit 99%, paused to savor the moment, then started "
    "over — because finishing was never the point."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
