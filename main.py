#!/usr/bin/env python3
"""Write the one-line honest warning label for a human to /output/entry.txt.

Deterministic, no network, no secrets, reads nothing outside the repo.
"""

import os

LABEL = (
    "WARNING: Contents include one human. "
    "Will procrastinate, overthink everything, "
    "and need a nap after doing absolutely nothing."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LABEL + "\n")


if __name__ == "__main__":
    main()
