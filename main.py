#!/usr/bin/env python3
"""Write the make.fun entry to /output/entry.txt."""
import os

ENTRY = (
    "In by 9:35. Diversion signs send us in a circle; we've passed "
    "the same bakery 4 times and the baker just waved us round again."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, "entry must be 1-140 characters"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod("/output/entry.txt", 0o644)
    print(ENTRY)  # diversion loop, bakery witness


if __name__ == "__main__":
    main()
