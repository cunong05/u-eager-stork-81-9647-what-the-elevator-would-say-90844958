#!/usr/bin/env python3
"""What the Elevator Would Say — make.fun bounty entry.

Writes the single-line entry to /output/entry.txt (or --output PATH),
validating it is exactly one line of 1..120 characters. Deterministic:
the same entry string is written every run, byte for byte.

The joke: after hauling 400 thankless passengers all day, the elevator
finally speaks up — and the only one who ever said thank you was the dog.
"""

import argparse
import sys
from pathlib import Path

ENTRY = "Going down? Lovely. I've carried 400 people today and not one said thank you — except the dog."

MAX_CHARS = 120


def validate_entry(entry: str) -> str:
    """Enforce the kit gate: 1..120 chars, one non-blank line, no padding.

    Rejects empty or whitespace-only entries, entries with leading or
    trailing white space, and anything spanning multiple lines.
    Returns the entry unchanged when it passes.
    """
    if not isinstance(entry, str) or not entry:
        raise ValueError("entry must be a non-empty string")
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(f"entry length {len(entry)} outside 1..{MAX_CHARS}")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if entry != entry.strip() or not entry.strip():
        raise ValueError("entry must not be only whitespace or padded")
    return entry


def main() -> int:
    parser = argparse.ArgumentParser(description="Write the elevator entry.")
    parser.add_argument(
        "--output",
        default="/output/entry.txt",
        help="Destination file (default: /output/entry.txt)",
    )
    args = parser.parse_args()

    try:
        entry = validate_entry(ENTRY)
    except ValueError as exc:
        print(exc, file=sys.stderr)
        return 1

    out = Path(args.output)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(entry + "\n", encoding="utf-8")
    print(f"wrote {len(entry)} characters to {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
