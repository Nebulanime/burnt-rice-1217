#!/usr/bin/env python3
"""Write the make.fun bounty entry to /output/entry.txt.

The entry is stored verbatim below and written byte-for-byte, with no
trailing newline.
"""

import os

# Approved entry text: exactly three lines, no trailing newline.
ENTRY = """1. Do not stir: spoon pale top rice into bowl, stopping 2 cm above browned grains.
2. Cover damp cloth 8 minutes; lift to vent smoky steam away.
3. Fluff with fork for separate grains, serve."""

OUTPUT_DIR = "/output"
OUTPUT_FILENAME = "entry.txt"
MAX_CHARS = 280
LINE_COUNT = 3


def validate_entry(entry):
    """Raise ValueError unless the entry satisfies the format rules."""
    if not entry:
        raise ValueError("entry must be non-empty")
    if entry.endswith(("\n", "\r")):
        raise ValueError("entry must not end with a newline")
    if "\r" in entry:
        raise ValueError("entry must use LF line endings")
    if len(entry) > MAX_CHARS:
        raise ValueError("entry must be at most %d characters" % MAX_CHARS)
    lines = entry.split("\n")
    if len(lines) != LINE_COUNT:
        raise ValueError("entry must be exactly %d lines" % LINE_COUNT)
    if any(not line for line in lines):
        raise ValueError("entry lines must be non-empty")


def write_entry(entry, output_dir=OUTPUT_DIR):
    """Write the entry exactly as stored, without a trailing newline."""
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, OUTPUT_FILENAME)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(entry)
    return path


def main():
    validate_entry(ENTRY)
    path = write_entry(ENTRY)
    print("Wrote %d characters to %s" % (len(ENTRY), path))


if __name__ == "__main__":
    main()
