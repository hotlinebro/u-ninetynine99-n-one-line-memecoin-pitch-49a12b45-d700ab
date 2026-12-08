#!/usr/bin/env python3
"""One-Line Memecoin Pitch entry.

Writes a single funny sentence pitching an invented memecoin to
/output/entry.txt. Deterministic: same output on every run, no network,
no git history, no files outside this repository.
"""

import os

ENTRY = (
    "UNSUBSCRIBE: the only coin you can never unsubscribe from, "
    "no matter how many times you click it."
)

# Gate words the house rules forbid anywhere in the entry.
BANNED = ("pxio", "quoter", "swap", "claim", "$0")


def validate(entry: str) -> None:
    """Self-check: the gate refuses anything but one sentence of 1-160 chars."""
    if not entry or entry.strip() != entry:
        raise ValueError("entry must be non-empty with no surrounding whitespace")
    if not 1 <= len(entry) <= 160:
        raise ValueError(f"entry is {len(entry)} chars, must be 1-160")
    if entry.count("\n") != 0:
        raise ValueError("entry must be a single line")
    if entry.count(".") != 1 or not entry.endswith("."):
        raise ValueError("entry must be exactly one sentence ending in a period")
    lowered = entry.lower()
    for word in BANNED:
        if word in lowered:
            raise ValueError(f"entry contains banned word: {word}")


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
