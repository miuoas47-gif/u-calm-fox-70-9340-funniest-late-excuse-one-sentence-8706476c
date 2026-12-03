#!/usr/bin/env python3
"""Funniest Late Excuse: One Sentence, Judged.

Writes a single-sentence excuse for arriving late to a meeting to
$MAKEFUN_OUTPUT_DIR/entry.txt (falling back to /output/entry.txt).

The excuse is one sentence, 102 characters: an absurd cause (time travel
gone wrong) with the twist landing at the very end -- having to walk back
from Tuesday. No stock reason, no setup wasted.

Stdlib only, no network, no arguments, deterministic: every run writes
byte-identical output.
"""

import os
import sys

LINE = "Sorry I'm late, I time-travelled here but overshot by forty minutes and had to walk back from Tuesday."


def main() -> int:
    line = LINE

    # Validate the gate before writing: UTF-8 text, 1 to 199 characters,
    # not only whitespace, exactly one line and exactly one sentence.
    if not line or not line.strip():
        print("error: entry line is empty or only whitespace", file=sys.stderr)
        return 1
    if len(line) > 199:
        print(f"error: entry line is {len(line)} characters, over the 199 cap", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("error: entry line must be a single line", file=sys.stderr)
        return 1
    if line.count(".") != 1 or not line.endswith("."):
        print("error: entry line must be exactly one sentence", file=sys.stderr)
        return 1
    # No other sentence-ending punctuation may sneak in either: the whole
    # joke has to land in one sentence, not one sentence plus a fragment.
    if "?" in line or "!" in line or ";" in line:
        print("error: entry line must be exactly one sentence", file=sys.stderr)
        return 1
    if line != line.strip():
        print("error: entry line has leading or trailing whitespace", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")

    data = line.encode("utf-8")
    with open(out_path, "wb") as f:
        f.write(data)

    # Read-back verification: the file must hold exactly what we validated.
    with open(out_path, "rb") as f:
        written = f.read()
    if written != data:
        print("error: read-back mismatch on entry.txt", file=sys.stderr)
        return 1
    text = written.decode("utf-8")
    if text != line:
        print("error: read-back text mismatch on entry.txt", file=sys.stderr)
        return 1

    print(f"Wrote {len(line)}-character ({len(data)}-byte) excuse to {out_path}")
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
