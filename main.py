# SPDX-License-Identifier: MIT
"""Write one cold brew concentrate recipe to /output/entry.txt."""

import os

TEXT = (
    "Jar: 100g coarse coffee (sea salt) + 600g cold water (1:6); stir 10s. "
    "Cover, fridge 18h. Paper-filter, let drip—never squeeze grounds "
    "(bitterness!). Dilute 1:2 water/milk over ice."
)

DEST = "/output/entry.txt"


def main():
    if not 1 <= len(TEXT) <= 180 or not TEXT.strip():
        raise ValueError(f"recipe must be 1-180 characters, got {len(TEXT)}")
    os.makedirs(os.path.dirname(DEST), exist_ok=True)
    with open(DEST, "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
