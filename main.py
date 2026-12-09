#!/usr/bin/env python3
"""Describe Your Cat in One Line.

Writes one line (122 characters) describing Kiko the cat to
/output/entry.txt.
"""
import os

LINE = "Kiko, a grey cat with one white sock, murdered my houseplant, blamed the dog, and now naps in the empty pot like a trophy."


def main():
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters,
    # one line, not only white space — refuse to write anything else.
    if "\n" in LINE or not 1 <= len(LINE) <= 200 or not LINE.strip():
        raise ValueError("entry must be a single line of 1-200 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
