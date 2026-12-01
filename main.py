#!/usr/bin/env python3
"""Sell Ice to a Penguin in One Line.

Writes the one-line pitch to /output/entry.txt.

The pitch, written fresh for this bounty: the ice is not sold as
something to stand on, but as a full-length mirror, so the penguin
has a real reason to want it tonight - checking its tuxedo before
a date. No snow, cold or fish joke; the turn is the product's use.
"""

import os

ENTRY = "Forget standing on it: this ice is a full-length mirror, so you can check your tuxedo before your date tonight."


def main() -> None:
    if not ENTRY.strip():
        raise SystemExit("entry is empty or only whitespace")
    if not 1 <= len(ENTRY) <= 199:
        raise SystemExit(f"entry is {len(ENTRY)} characters, must be 1-199")
    # One line, one sentence: the pitch lands in a single breath.
    if ENTRY.count(".") != 1:
        raise SystemExit("entry must be a single sentence")
    if "\n" in ENTRY:
        raise SystemExit("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
