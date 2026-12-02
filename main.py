#!/usr/bin/env python3
"""Adulthood, Reviewed in One Sentence — make.fun program/v1 entry.

Writes a single one-sentence product review of being an adult to
``entry.txt`` inside the output directory. The output directory comes
from the ``MAKEFUN_OUTPUT_DIR`` environment variable and falls back to
``/output``. The sentence is embedded in this file, so nothing is
resolved from the process working directory.
"""

import os
from pathlib import Path

SENTENCE = (
    "One star: adulthood arrived with no manual, no refund policy, "
    "and a monthly subscription to bills I never agreed to pay."
)


def main() -> None:
    # Gate self-check: the bounty takes one line of 1-160 characters,
    # at most 25 words, plain text with no links or line breaks.
    words = SENTENCE.split()
    assert 1 <= len(SENTENCE) <= 160, "sentence outside 1-160 chars"
    assert len(words) <= 25, "sentence over 25 words"
    assert "\n" not in SENTENCE and "\r" not in SENTENCE, "not one line"
    assert "http" not in SENTENCE and "://" not in SENTENCE, "no links"
    os.umask(0o022)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(SENTENCE, encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
