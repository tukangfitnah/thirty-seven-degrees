#!/usr/bin/env python3
"""Thirty-Seven Degrees: one excuse from a smart fridge at 2 AM.

The fridge does not deny the empty shelves. It pleads its job
description -- holding 37 degrees -- against a named thief who
arrived at a precise minute carrying two spoons. Fixed string,
standard library only, no network, no input, byte-identical runs.

Usage: python3 main.py [outdir]  (default /output)
"""

import os
import sys

# "Two spoons" ends the line on purpose: one spoon is hunger,
# two spoons is a plan the fridge was never rated to stop.
LINE = (
    "Sorry, Maya: 37 degrees is my whole job. "
    "Leo arrived at 1:22, two spoons."
)
MAX_CHARS = 100  # sealed gate: 1 to 100 UTF-8 characters
MAX_WORDS = 15   # brief: at most 15 words


def main(argv):
    out_dir = argv[1] if len(argv) > 1 else "/output"
    if not LINE.strip() or "\n" in LINE:
        print("error: line must be one non-empty line", file=sys.stderr)
        return 1
    if len(LINE) > MAX_CHARS or len(LINE.split()) > MAX_WORDS:
        print("error: line exceeds the gate", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    os.chmod(target, 0o644)
    print(f"wrote {target} ({len(LINE)} chars, {len(LINE.split())} words)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
