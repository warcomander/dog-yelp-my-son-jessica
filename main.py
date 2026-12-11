#!/usr/bin/env python3
"""Two Stars, Forgave Him by Morning.

A dog reviews the man it lives with the way a diner reviews a
restaurant. The grievance is a demotion: introduced to four
girlfriends as the man's son, then evicted from his own side of
the bed for Jessica. The pardon is bought with bacon, because a
dog's loyalty has a price and it is cured pork.

Writes the single review line to /output/entry.txt, honouring
MAKEFUN_OUTPUT_DIR when the harness sets it. No network, no
randomness, standard library only.
"""

import os
from pathlib import Path

STARS = "2 stars."
DEMOTION = (
    "He introduced me to 4 girlfriends as 'my son,' then gave "
    "Jessica my side of the bed."
)
# The verdict a Yelp reviewer owes the reader: why, after all
# that, this customer keeps coming back. Bacon. It is the bacon.
PARDON = (
    "I forgave him by morning. She brought bacon, "
    "and I am not made of stone."
)
REVIEW = " ".join([STARS, DEMOTION, PARDON])


def emit() -> Path:
    # Gate: exactly one UTF-8 line of 1..199 characters. The exact
    # length is pinned so a stray edit cannot silently ship a
    # different review than the one that was judged.
    if len(REVIEW) != 166:
        raise ValueError(f"review is {len(REVIEW)} chars, expected 166")
    if not REVIEW.strip() or "\n" in REVIEW or "\r" in REVIEW:
        raise ValueError("review must be one non-blank line")
    target_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.txt"
    target.write_text(REVIEW, encoding="utf-8", newline="")
    return target


if __name__ == "__main__":
    emit()
