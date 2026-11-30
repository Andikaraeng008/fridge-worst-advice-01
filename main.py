"""Fridge's Worst Advice entry.

Writes one line of terrible advice from a smart fridge to its owner,
to the absolute output path the grader reads: /output/entry.txt
"""

import os

LINE = "You open my door 38 times a day just to stare at the same leftovers, so my advice is to put a mirror on the shelf and call the staring a workout."

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def main():
    if not 1 <= len(LINE) <= 280:
        raise ValueError("line must be 1-280 characters, got %d" % len(LINE))
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
