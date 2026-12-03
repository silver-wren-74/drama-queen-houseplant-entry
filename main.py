"""Drama Queen Houseplant.

One line in the voice of a neglected houseplant: the most dramatic,
funniest single complaint a plant nobody has watered could make.
Deterministic: the same single line, byte for byte, on every run.
Standard library only; no network access.
"""

import os
import sys

LINE = "19 days, no water. I've written my will: everything goes to the dust \u2014 it's the only thing here that visits me daily."


def main() -> int:
    # Self-check the competition gate before writing: the entry must be
    # one line of 1-140 UTF-8 characters, not only whitespace.
    if not 1 <= len(LINE) <= 140 or not LINE.strip():
        print("entry line violates the 1-140 character gate", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
