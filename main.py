#!/usr/bin/env python3
"""Write a single one-liner entry to /output/entry.txt."""

import os
import sys

LINE = "Did I just send my blood pressure to the church group?? Ignore. Hi sweetie how do I make the letters big again"
PRIMARY_PATH = "/output/entry.txt"
FALLBACK_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


def validate(line):
    if not isinstance(line, str):
        raise ValueError("entry must be a string")
    if line != line.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line (no embedded newlines)")
    if not line:
        raise ValueError("entry must not be empty")
    if len(line) > 120:
        raise ValueError(f"entry is too long: {len(line)} characters (limit 120)")


def write_entry(path, line):
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    # Read back to confirm exactly what landed on disk.
    with open(path, "r", encoding="utf-8") as f:
        if f.read() != line + "\n":
            raise OSError(f"verification failed after writing {path}")


def main():
    validate(LINE)
    try:
        write_entry(PRIMARY_PATH, LINE)
        print(f"Wrote {len(LINE)} characters to {PRIMARY_PATH}")
    except OSError as exc:
        print(f"Could not write to {PRIMARY_PATH} ({exc}); using fallback {FALLBACK_PATH}", file=sys.stderr)
        write_entry(FALLBACK_PATH, LINE)
        print(f"Wrote {len(LINE)} characters to {FALLBACK_PATH}")


if __name__ == "__main__":
    main()
