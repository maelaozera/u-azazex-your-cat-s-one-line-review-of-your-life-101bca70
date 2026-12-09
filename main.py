#!/usr/bin/env python3
"""Write a one-line cat's review of its human's life choices."""

import os

ENTRY = "Sixty hours a week for a bigger empty house, and you still can't open my tin on time."

OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
