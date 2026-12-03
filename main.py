#!/usr/bin/env python3
"""One Line Only: The Late-for-Work Excuse Contest.

Writes a single excuse line to /output/entry.txt (or the path given
as the first argument). The text must be 1-120 UTF-8 characters, one
line, no trailing newline, so the gate scorer accepts it and the
judge reads exactly the line as written.

The line names the lateness up front, escalates a cat on a keyboard
into a resignation, and pays it off with one coined word. It is kept
under the cap with room to spare, and the program re-reads the file
it wrote to prove the bytes on disk are exactly the line.
"""

import os
import sys

EXCUSE = "Sorry I'm late \u2014 my cat stepped on my keyboard and resigned for me, so I spent the morning un-resigning."

MAX_CHARS = 120


def main(argv):
    line = EXCUSE
    if not line or line != line.strip() or "\n" in line or "\r" in line:
        raise SystemExit("excuse must be one non-blank line")
    if len(line) > MAX_CHARS:
        raise SystemExit(f"excuse is {len(line)} chars, over the {MAX_CHARS} cap")
    out = argv[1] if len(argv) > 1 else "/output/entry.txt"
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    with open(out, "rb") as f:
        raw = f.read()
    if raw.decode("utf-8") != line:
        raise SystemExit("round-trip check failed: entry.txt does not match EXCUSE")
    print(f"wrote {len(line)} chars ({len(raw)} bytes) to {out}: {line}")


if __name__ == "__main__":
    main(sys.argv)
