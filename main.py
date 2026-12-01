"""Fridge's Worst Advice resubmit entry.

Writes the selected worst-advice line (eat the whole cake at 2 a.m.,
calories cannot find you in the dark, 116 karakter, tanpa em dash)
to the absolute output path the grader reads.
"""

from os import environ, makedirs
from os.path import join

ADVICE = "My advice: eat the whole cake at 2 a.m., because calories cannot find you in the dark, and I will hide the evidence."


def main():
    out_dir = environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    makedirs(out_dir, exist_ok=True)
    with open(join(out_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(ADVICE)


if __name__ == "__main__":
    main()
