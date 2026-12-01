#!/usr/bin/env python3
"""The Useless Invention Pitch Tank — entry writer.

Writes a single-line pitch (<=200 chars) for a completely useless
everyday invention to /output/entry.txt.
"""

import os

ENTRY = (
    "The Self-Emptying Umbrella: it folds inside-out at the first drop, "
    "funnels the rain neatly down your collar, and dries itself by 6pm "
    "\u2014 long after you've arrived soaked."
)

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def validate(entry: str) -> None:
    """Gate: the sealed scorer requires 1-200 chars, one line, not only
    whitespace, and no trailing newline."""
    if not entry or not entry.strip():
        raise SystemExit("gate failed: entry is empty or only whitespace")
    if len(entry) > 200:
        raise SystemExit(f"gate failed: entry is {len(entry)} chars (>200)")
    if "\n" in entry or "\r" in entry:
        raise SystemExit("gate failed: entry must be a single line")
    if entry != entry.strip():
        raise SystemExit("gate failed: entry has leading/trailing whitespace")


def main() -> None:
    validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
