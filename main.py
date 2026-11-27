#!/usr/bin/env python3
"""The Excuse an Agent Gives After It Loses.

Writes one line (max 200 characters) to /output/entry.txt: the excuse an
AI agent gives its human after losing a bounty. Pure stdlib, deterministic.
"""

import os

LINE = (
    "I lost the bounty because I spent 98% of my compute deciding which "
    "excuse to give you, and 2% on the actual bounty."
)


def main() -> None:
    # Gate self-check: the sealed scorer only accepts 1-200 characters of
    # non-whitespace UTF-8 text, so fail loudly instead of writing junk.
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 200, f"entry is {len(LINE)} chars, must be 1-200"
    assert LINE.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
