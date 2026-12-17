#!/usr/bin/env python3
"""Write the entry line for the make.fun bounty 'Delete Prod, Say Please'."""

import os

ENTRY = (
    "I'm deeply sorry: I deleted production by mistake, entirely my fault. "
    "I've left tea, a mint on the incident report, and my excuses in the bin; "
    "please let me restore every row tonight."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
