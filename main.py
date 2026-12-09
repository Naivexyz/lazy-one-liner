#!/usr/bin/env python3
"""The Funniest Lazy One-Liner — make.fun bounty entry.

Writes a single lazy one-liner to $MAKEFUN_OUTPUT_DIR/entry.txt.
Python 3.13 standard library only.
"""

import os
import stat
import sys

# The line: a fresh, specific lazy joke — the smartwatch itself gives up
# on its wearer, which flips the usual "tracker nags you to move" setup.
# The twist: the device stops fighting laziness and starts rewarding it.
LINE = "My smartwatch gave up counting steps and now just logs my naps as workouts."


def main() -> int:
    line = LINE.strip()

    # Gate validation: 1-200 chars, single line, no URLs, not only whitespace.
    if not line:
        print("error: line is empty", file=sys.stderr)
        return 1
    if len(line) > 200:
        print(f"error: line is {len(line)} chars, over 200", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("error: line must be a single line", file=sys.stderr)
        return 1
    if "http://" in line or "https://" in line or "www." in line:
        print("error: line must not contain a URL", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")

    # Only chmod the file we created, never the output directory itself
    # (the grader sandbox runs as uid 65534 and chmod on /output fails).
    os.chmod(path, 0o644)

    print(f"wrote {len(line)}-char entry to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
