#!/usr/bin/env python3
"""Defend Your Weirdest Food Combo in One Line.

Writes a single line (under 200 characters) defending a weird food
combination to /output/entry.txt and prints it to stdout.
"""

import os

LINE = (
    "Peanut butter on a hot dog: the sausage is still sizzling off the "
    "grill, the peanut butter melts over it, and by the third bite the "
    "bun is basically satay."
)

MAX_CHARS = 199


def check(line: str) -> None:
    """Self-check: the brief demands one line, 1-199 chars, non-blank."""
    assert line == line.strip(), "line has leading/trailing whitespace"
    assert "\n" not in line, "line must be a single line"
    assert 1 <= len(line) <= MAX_CHARS, (
        f"line is {len(line)} chars, must be 1-{MAX_CHARS}"
    )
    assert line.strip(), "line must not be only whitespace"
    # The defense must name the pairing and give its reason.
    assert "Peanut butter" in line and "hot dog" in line
    assert "satay" in line


def main() -> None:
    check(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
