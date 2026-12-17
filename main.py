#!/usr/bin/env python3
"""The Funniest Three-Word Production Outage Alert.

Writes a single hilarious three-word production outage alert with a
brief parenthetical reason to /output/entry.txt.

Stdlib only. Deterministic: the same line on every run.
"""

import os

ALERT = "Rollback Rolled Back (the rollback failed too)"


def _check_form(line: str) -> None:
    """Guard the gate: exactly 3 words before the paren, max 140 chars."""
    head = line.split("(", 1)[0].strip()
    assert len(head.split()) == 3, f"expected 3 words before paren, got: {head!r}"
    assert 1 <= len(line) <= 140, f"expected 1-140 chars, got {len(line)}"


def main() -> None:
    _check_form(ALERT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ALERT + "\n")


if __name__ == "__main__":
    main()
