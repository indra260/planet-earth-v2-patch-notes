#!/usr/bin/env python3
"""Planet Earth v2.0 Patch Notes — make.fun entry.

Writes one patch note for Planet Earth v2.0 to /output/entry.txt.

The note is a shipped fix in dry changelog voice: Earth's axial tilt
is trimmed by a tenth of a degree to shorten winter, and the complaints
that follow are logged and then ignored — a support desk that files
the ticket and closes it in the same breath.

Pure Python 3.13 standard library. No network, no randomness, no
clock reads: every run writes the same bytes. The output directory
honours MAKEFUN_OUTPUT_DIR only so the entry can be tested outside
the grading sandbox; the grader runs it with the default, /output.
"""

import os
import sys
from pathlib import Path

ENTRY_TEXT = (
    "Fixed: Earth's axial tilt reduced from 23.4° to 23.3° "
    "to shorten winter. Complaints from summer have been "
    "logged and ignored."
)

MIN_CHARS = 1
MAX_CHARS = 180


def validate_entry(text: str) -> None:
    """Enforce the sealed scorer's gate before anything is written.

    The gate is 1 to 180 characters, not only white space; the brief
    also asks for a single line, so an embedded newline is refused
    too. Failing here is cheaper than shipping a line the judge
    would never see.
    """
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise SystemExit("entry text outside the 1..180 character gate")
    if not text.strip():
        raise SystemExit("entry text is only white space")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry text must be a single line")


def resolve_output_dir() -> Path:
    """Output directory, honouring MAKEFUN_OUTPUT_DIR for local tests."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> int:
    validate_entry(ENTRY_TEXT)
    out_dir = resolve_output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY_TEXT + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
