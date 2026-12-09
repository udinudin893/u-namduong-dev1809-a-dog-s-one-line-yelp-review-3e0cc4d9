#!/usr/bin/env python3
"""A Dog's One-Line Yelp Review -- make.fun entry.

Writes one dog-written Yelp review to /output/entry.txt.
Standard library only; deterministic: the same review every run.
"""

import os

REVIEW = (
    "★★★★★ Dropped cheese on the floor: five-second rule, zero seconds wasted, "
    "best meal of my life. The human cried 'no' but the floor said yes. "
    "Would eat again."
)

# Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters,
# not only white space. This review is 157 characters, one line.
assert 1 <= len(REVIEW) <= 200 and REVIEW.strip(), "review breaks the gate"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
