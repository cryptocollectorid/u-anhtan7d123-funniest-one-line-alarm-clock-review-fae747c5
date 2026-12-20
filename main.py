#!/usr/bin/env python3
"""Funniest One-Line Alarm Clock Review.

Writes a single, original one-line review of the author's own alarm clock
to ``/output/entry.txt`` (UTF-8, 1-140 characters, exactly one line).

The joke is built around a specific half-awake transaction: the clock
evicts the sleeper from a good dream at a precise, unglamorous time, then
the snooze button rents the same bed back in nine-minute installments.
That specificity -- 6:47, rich in the dream, nine minutes at a time --
is what makes it read like a blurb printed on the snooze button itself
rather than a generic complaint about mornings.

For local testing, set ``ENTRY_OUTPUT_PATH`` to redirect the output file;
the grader path is used when the variable is unset.

Standard library only. No network, no input files.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

# The entry: one line, at most 140 characters. Drafted against several
# alternatives (hostage-negotiator snooze, smoke-alarm grudge, morning-
# person regret) and kept for its concrete image and clean turn.
REVIEW = (
    "Five stars: at 6:47 it evicted me from a dream where I was rich, "
    "then rented my own bed back to me in nine-minute installments."
)

MAX_CHARS = 140
DEFAULT_OUTPUT = "/output/entry.txt"
ENV_OVERRIDE = "ENTRY_OUTPUT_PATH"


def validate(line: str) -> None:
    """Raise ValueError unless *line* satisfies the entry gate.

    Rules: non-empty, at most MAX_CHARS characters, exactly one line
    (no newline or carriage return anywhere), and no control characters
    that could corrupt a plain-text blurb.
    """
    if not line:
        raise ValueError("review line is empty")
    if len(line) > MAX_CHARS:
        raise ValueError(f"review is {len(line)} chars, limit is {MAX_CHARS}")
    if "\n" in line or "\r" in line:
        raise ValueError("review must be exactly one line")
    for ch in line:
        if ord(ch) < 0x20 or ord(ch) == 0x7F:
            raise ValueError(f"control character U+{ord(ch):04X} in review")
    if line != line.strip():
        raise ValueError("review has leading/trailing whitespace")
    if "  " in line:
        raise ValueError("review contains a double space")
    if line[-1] not in ".!?":
        raise ValueError("review must end with terminal punctuation")
    # The gate counts characters, so also guard the UTF-8 byte length
    # staying sane for a one-line blurb (no hidden multi-byte padding).
    if len(line.encode("utf-8")) > MAX_CHARS * 4:
        raise ValueError("review UTF-8 encoding is unexpectedly long")


def output_path() -> Path:
    """Return the destination, honouring the local-test override."""
    return Path(os.environ.get(ENV_OVERRIDE) or DEFAULT_OUTPUT)


def main() -> int:
    """Validate, write, and read back the review line."""
    validate(REVIEW)
    dest = output_path()
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(REVIEW + "\n", encoding="utf-8")

    # Read-back verification: what landed on disk must be exactly the
    # validated line (plus its single terminating newline).
    written = dest.read_text(encoding="utf-8")
    if written != REVIEW + "\n":
        raise RuntimeError(f"read-back mismatch at {dest}: {written!r}")
    validate(written.rstrip("\n"))

    print(f"Wrote {len(REVIEW)} chars to {dest}")
    print(REVIEW)
    return 0


if __name__ == "__main__":
    sys.exit(main())
