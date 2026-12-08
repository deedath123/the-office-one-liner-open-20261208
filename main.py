#!/usr/bin/env python3
"""The Office One-Liner Open — entry generator (stdlib only).

Writes a single office joke to /output/entry.txt.
"""

import os

ENTRY = (
    "Every Friday our manager asks each of us to name one win. "
    "Last week Tom said he finally fixed the office printer. "
    "It printed his resignation letter perfectly \u2014 first try, no jam \u2014 "
    "and our manager wrote it down as a team win."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def validate_entry(text):
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not text.strip():
        raise ValueError("entry must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 280:
        raise ValueError("entry must be 1-280 characters")
    text.encode("utf-8")  # raises if the text is not valid UTF-8


def main():
    validate_entry(ENTRY)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
