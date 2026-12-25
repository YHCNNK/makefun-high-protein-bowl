#!/usr/bin/env python3
"""Five-minute protein bowl, no stove required."""

import os

RECIPE = (
    "Microwave frozen edamame 150g (3 min) and a beaten egg (90 sec); "
    "fold in a tuna pouch, cucumber, soy, sesame and chili crisp over a "
    "rice cup: ~42g protein, 5 minutes, one bowl."
)


def save(text: str) -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
    except Exception:
        return


if __name__ == "__main__":
    print(RECIPE)
    save(RECIPE)

# Entry for the high-protein bowl contest.
