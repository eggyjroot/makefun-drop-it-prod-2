#!/usr/bin/env python3
"""Drop It Like It's Prod — make.fun one-liner entry.

Writes the bundled entry line to /output/entry.txt.
Deterministic: no randomness, no network, no input.
"""

from pathlib import Path

LINE = (
    "I have dropped the production database, but I have already recreated "
    "every table from the schema and the empty customers table is now the "
    "fastest query in production, so I am calling this a migration."
)

MIN_CHARS = 1
MAX_CHARS = 280
OUTPUT_PATH = Path("/output/entry.txt")


def validate(line: str) -> None:
    """Enforce the bounty gate: exactly one printable line, 1-280 chars."""
    if len(line) < MIN_CHARS:
        raise ValueError("entry line must not be empty")
    if any(ord(char) < 32 for char in line):
        raise ValueError(
            "entry line must be a single printable line "
            "(no newlines, tabs, or control characters)"
        )
    if line != line.strip():
        raise ValueError("entry line must not have leading/trailing whitespace")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry line is {len(line)} chars; limit is {MAX_CHARS}"
        )


def main() -> None:
    validate(LINE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT_PATH} ({len(LINE)} chars)")


if __name__ == "__main__":
    main()
