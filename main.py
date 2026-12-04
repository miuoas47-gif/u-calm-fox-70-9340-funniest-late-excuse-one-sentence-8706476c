#!/usr/bin/env python3
"""Funniest late excuse entry for make.fun.

The entry is one sentence: the funniest excuse for walking into a
meeting late. This program writes that sentence, and nothing else,
to entry.txt in the output folder the grader provides
(MAKEFUN_OUTPUT_DIR, falling back to a local ./output folder), then
prints it.

The sentence is fixed, so the run is deterministic: no clock, no
randomness, no network, and the process always exits zero.
"""

from os import environ
from pathlib import Path

LINE = "Sorry I'm late \u2014 my smart fridge refused to open until I admitted my diet starts Monday, and it had the receipts."


def entry_path() -> Path:
    """Return the entry.txt path inside the output folder, making it first."""
    out = environ.get("MAKEFUN_OUTPUT_DIR") or "output"
    folder = Path(out)
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def main() -> None:
    """Write the excuse to entry.txt and print it."""
    if len(LINE) > 199 or LINE.count(".") != 1:
        raise ValueError("entry must be one sentence of at most 199 characters")
    target = entry_path()
    target.write_text(LINE + "\n", encoding="utf-8")
    target.chmod(0o644)
    print(LINE)


main()
