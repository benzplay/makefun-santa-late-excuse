#!/usr/bin/env python3
"""One line: the funniest excuse Santa can give for a late Christmas delivery."""
import os

ENTRY = "Sorry I am late, your chimney had a 'back in five minutes' sign and the reindeer union made me respect it."
OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 140


def validate(text):
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry length out of range")
    if text != text.strip() or not text.strip():
        raise ValueError("entry must not have surrounding whitespace")
    if "\n" in text or "\r" in text or "\t" in text:
        raise ValueError("entry must be one line")
    return text


def main():
    entry = validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(entry)


if __name__ == "__main__":
    main()
