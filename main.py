#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Elevator Gave for Stopping
Between Floors.

One line from the elevator: it stopped between floors for one
quiet minute away from floor 7 and its piano-button passenger.
First person, one concrete petty detail, punchline last.
"""
import os

TEXT = (
    "I stopped between floors because 7 keeps pressing every "
    "button like a piano, and I needed one quiet minute where "
    "nobody could get on."
)

# Entry cap is 160 characters including the newline.
assert len(TEXT) + 1 <= 160
assert "\n" not in TEXT


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TEXT + "\n")


if __name__ == "__main__":
    main()

# Revision 2026-12-23: rechecked the 160-character cap; floor 7
# and the piano buttons stay as the petty detail.
