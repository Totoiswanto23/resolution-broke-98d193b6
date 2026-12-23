#!/usr/bin/env python3
"""Write the broken-resolution one-liner for the make.fun bounty.

One funny line of at most 160 characters: the New Year's resolution
already broken, and how. Pure stdlib, deterministic.
"""

import os
import sys

# The loophole is the joke: the resolution died one minute into January,
# killed by a search for a technicality.
ENTRY = (
    "My resolution was no phone in bed; I broke it at 12:01 a.m. "
    "Googling whether it counts if it's technically already January."
)


def build_entry() -> str:
    """Validate the line against the 1-160 character gate."""
    if not 1 <= len(ENTRY) <= 160:
        raise ValueError("the entry must fit the 1-160 character gate")
    if not ENTRY.strip() or "\n" in ENTRY:
        raise ValueError("the entry must be one non-blank line")
    return ENTRY


def main() -> int:
    entry = build_entry()
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(entry + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
