#!/usr/bin/env python3
"""The End Is Nigh entry: writes one doomsday prediction line.

The line names the day the world ends and a short funny reason, in one
line of 1-200 characters: New Year's Eve, when the trial runs out.
The program writes it to $MAKEFUN_OUTPUT_DIR/entry.txt and reads it
back to verify it.
"""

import os
import sys

LINE = "December 31, 2026: the world ends at midnight, when the universe's free trial runs out and nobody pays to renew it."

def main():
    if not 1 <= len(LINE) <= 200:
        sys.exit("entry line must be 1-200 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    with open(path, "r", encoding="utf-8") as f:
        if f.read() != LINE:
            sys.exit("entry.txt did not round-trip byte-for-byte")

if __name__ == "__main__":
    main()
