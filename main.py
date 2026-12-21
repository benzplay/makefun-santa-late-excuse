#!/usr/bin/env python3
# Santa arrives late, parcel in hand, excuse polished to one line.
# The checker below guards the length before anything is written.
from pathlib import Path

LINE = (
    "Sorry I am late, your chimney had a 'back in five minutes' sign "
    "and the reindeer union made me respect it."
)
LIMIT = 140
DESTINATION = Path("/output/entry.txt")


def checked(line):
    problems = []
    if not line:
        problems.append("the excuse is empty")
    if len(line) > LIMIT:
        problems.append("the excuse runs past %d characters" % LIMIT)
    if line != line.strip():
        problems.append("the excuse has padding at an edge")
    if any(mark in line for mark in ("\n", "\r", "\t")):
        problems.append("the excuse spills over one line")
    if problems:
        raise ValueError("; ".join(problems))
    return line


def deliver():
    text = checked(LINE)
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(text, encoding="utf-8", newline="")


if __name__ == "__main__":
    deliver()
