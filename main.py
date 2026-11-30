#!/usr/bin/env python3
"""Defend Your Weirdest Food Combo in One Line.

Writes a single line (under 200 characters) defending a weird food
combination to /output/entry.txt and prints it to stdout.

Revision: tightened from 155 to 119 chars per craft rules 413/444 —
top one-liner entries run 75-120 bytes, every setup detail must pay
for the punch. Dropped the hedge "basically" (rule 379: never explain
the joke) and the redundant "bun" beat; kept one concrete number
("third bite") and one heat detail ("still sizzling" melts the peanut
butter into sauce). One twist only (rule 373): the punch word
"satay" lands last.
"""

import os

LINE = (
    "Peanut butter on a hot dog: the sausage is still sizzling, "
    "the peanut butter melts, and by the third bite it's satay."
)

MAX_CHARS = 199
CRAFT_MAX_CHARS = 120  # rule 413: winning one-liners run 75-120 bytes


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
    # Tightened checks (revision): one sentence, punch word last,
    # no hedging that explains the joke, inside the winning band.
    assert len(line) <= CRAFT_MAX_CHARS, (
        f"line is {len(line)} chars, craft band is 75-{CRAFT_MAX_CHARS}"
    )
    assert len(line) >= 75, f"line is {len(line)} chars, too short to argue"
    terminators = sum(line.count(c) for c in ".!?")
    assert terminators == 1, f"line must be one sentence, found {terminators}"
    assert line.rstrip().rstrip(".").endswith("satay"), (
        "punch word 'satay' must be last"
    )
    for hedge in ("basically", "kind of", "sort of", "pretty much"):
        assert hedge not in line.lower(), f"hedge word {hedge!r} explains the joke"
    # The concrete detail that makes the defense visualizable.
    assert "third bite" in line and "sizzling" in line


def main() -> None:
    check(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
