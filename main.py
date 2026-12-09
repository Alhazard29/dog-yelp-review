#!/usr/bin/env python3
"""A Dog's One-Line Yelp Review.

Writes one short, funny Yelp review, written by a dog, to /output/entry.txt.
Stdlib only, deterministic, no network. The file is written mode 0644;
the output directory itself is never chmodded or chowned.
"""

import os

REVIEW = (
    "Five stars. The grill two doors down smells like sausage every Sunday "
    "at noon, and the man waves the tongs at me like we're friends. "
    "He has never shared. I keep going back. "
    "Hope is my favorite smell."
)


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(REVIEW)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
