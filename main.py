#!/usr/bin/env python3
"""Write one funny, boss-sayable excuse for missing a meeting.

The entry is a single English sentence. This program validates the
competition constraints before writing it and verifies the file by
reading it back afterwards.
"""

import os
from pathlib import Path


LINE = (
    "Sorry, I waited in the wrong Zoom for twenty minutes, "
    "nodding seriously at my own reflection."
)


MAX_CHARACTERS = 150
MAX_WORDS = 20


def validate(line: str) -> None:
    """Check every stated entry constraint."""
    assert line == line.strip(), "entry must not have surrounding whitespace"
    assert line.strip(), "entry must not be only whitespace"
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert 1 <= len(line) <= MAX_CHARACTERS, "entry must be 1 to 150 characters"
    assert len(line.split()) <= MAX_WORDS, "entry must be at most 20 words"

    sentence_endings = sum(line.count(mark) for mark in ".!?")
    assert sentence_endings == 1, "entry must be exactly one sentence"
    assert line.endswith((".", "!", "?")), "sentence must end with punctuation"


def main() -> None:
    validate(LINE)

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"

    expected = LINE + "\n"
    output_path.write_text(expected, encoding="utf-8")

    actual = output_path.read_text(encoding="utf-8")
    assert actual == expected, "read-back verification failed"
    validate(actual.rstrip("\n"))


if __name__ == "__main__":
    main()
