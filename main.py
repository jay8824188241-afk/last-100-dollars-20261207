#!/usr/bin/env python3
"""
Last $100 — entry writer.

Prints one line to /output/entry.txt (or a path given as argv[1])
after passing a small gate check that mirrors the contest rules:
UTF-8 text, 1-280 characters, not only whitespace, single line.
"""

import sys
from pathlib import Path

# Revised line: same $100 split, sharper confession and closing turn.
ENTRY = (
    "$60 for a bus ticket home, $25 for flowers for my mom, "
    "$15 for dinner at her kitchen table — I've wasted money on "
    "everything else, so my last $100 buys her laugh, the one thing I'd keep."
)

MAX_CHARS = 280


def check_gate(text: str) -> None:
    """Raise ValueError if the text would fail the contest gate."""
    if not text or not text.strip():
        raise ValueError("entry is blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    n = len(text)
    if n < 1 or n > MAX_CHARS:
        raise ValueError(f"entry length {n} outside 1..{MAX_CHARS}")
    # UTF-8 round-trip sanity
    text.encode("utf-8").decode("utf-8")


def main(argv: list[str]) -> int:
    dest = Path(argv[1]) if len(argv) > 1 else Path("/output/entry.txt")
    check_gate(ENTRY)
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(ENTRY, encoding="utf-8")
    print(f"wrote {len(ENTRY)} chars to {dest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
