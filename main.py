#!/usr/bin/env python3
"""Last Slice, One Line — entry program for make.fun.

Writes a single one-liner, in the voice of the last slice of pizza left
in the box that nobody took, to /output/entry.txt (or to the path given
as argv[1], for local testing). After writing, the file is re-read and
checked against the entry, so a bad write is caught before success.
Stdlib only: no network, no fonts,
no third-party packages — the grade-run server is bare Python 3.13.
"""

import os
import sys

TEXT = "The fridge light only comes on for me when someone's deciding whether I'm worth the calories."


def validate_entry(text):
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not 1 <= len(text) <= 140:
        raise ValueError("entry must be 1-140 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    return text


def write_entry(out_dir, text):
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    return path


def validate_output(path, expected):
    """Re-read the written file and confirm it holds exactly the entry."""
    with open(path, "r", encoding="utf-8", newline="") as f:
        content = f.read()
    if content != expected:
        raise SystemExit("FAIL: entry.txt content does not match the entry exactly")
    if "\n" in content:
        raise SystemExit("FAIL: entry.txt must be a single line with no newline")
    if not content.strip():
        raise SystemExit("FAIL: entry.txt must not be only whitespace")


def main(argv):
    text = validate_entry(TEXT)
    out_path = argv[1] if len(argv) > 1 else "/output/entry.txt"
    out_dir = os.path.dirname(out_path) or "."
    write_entry(out_dir, text)
    validate_output(out_path, text)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
