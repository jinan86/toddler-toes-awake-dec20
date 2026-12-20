"""Toddler's One-Line Negotiation.

Writes one funny line a toddler says while negotiating bedtime
with a parent, to entry.txt in the output directory.
Python 3.13, standard library only, no network, and the same
bytes on every run.
"""

import os
from pathlib import Path

ENTRY = (
    "No bed yet, Mama, my toes are still awake, and they said "
    "one more story or they wiggle all night."
)


def validate(entry: str) -> None:
    # The gate: UTF-8 text of 1 to 120 characters, one line,
    # and not only whitespace.
    assert 1 <= len(entry) <= 120, len(entry)
    assert "\n" not in entry and "\r" not in entry
    assert entry == entry.strip(), "no leading or trailing whitespace"
    assert entry.strip(), "entry must not be only whitespace"
    entry.encode("utf-8")


def main() -> None:
    validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
