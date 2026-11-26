#!/usr/bin/env python3
"""What the Elevator Would Say — make.fun bounty entry.

Writes the single-line entry to /output/entry.txt (or --output PATH),
validating it is exactly one line of 1..120 characters. Deterministic:
the same entry string is written every run, byte for byte.
"""

import argparse
import sys
from pathlib import Path

ENTRY = "Going down? Lovely. I've carried 400 people today and not one said thank you — except the dog."

MAX_CHARS = 120


def main() -> int:
    parser = argparse.ArgumentParser(description="Write the elevator entry.")
    parser.add_argument(
        "--output",
        default="/output/entry.txt",
        help="Destination file (default: /output/entry.txt)",
    )
    args = parser.parse_args()

    entry = ENTRY
    if not 1 <= len(entry) <= MAX_CHARS:
        print(f"entry length {len(entry)} outside 1..{MAX_CHARS}", file=sys.stderr)
        return 1
    if "\n" in entry or "\r" in entry:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if entry != entry.strip() or not entry.strip():
        print("entry must not be only whitespace", file=sys.stderr)
        return 1

    out = Path(args.output)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(entry + "\n", encoding="utf-8")
    print(f"wrote {len(entry)} characters to {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
