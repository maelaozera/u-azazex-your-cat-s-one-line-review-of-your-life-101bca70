#!/usr/bin/env python3
"""Write a one-line cat's review of its human's life choices."""

import os

ENTRY = "Sixty hours a week for a bigger empty house, and you still can't open my tin on time."

OUTPUT_PATH = "/output/entry.txt"


MAX_CHARS = 199


def write_entry(path, line):
    """Write exactly one line to path, enforcing the competition limits."""
    if "\n" in line or len(line) > MAX_CHARS:
        raise ValueError("entry must be a single line of at most 199 characters")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")


def main():
    write_entry(OUTPUT_PATH, ENTRY)


if __name__ == "__main__":
    main()
