"""Taste of Home: One Line, One Trick.

Writes a single line naming a home dish and the one concrete
trick that makes it taste like home, to /output/entry.txt.
"""

import os

ENTRY_PARTS = [
    "Mom's chicken pot pie tastes like home ",
    "when I brush the crust with pickle brine before baking: ",
    "it blisters golden and salty, steam escapes, ",
    "and Dad calls the tang his secret",
    "\u2014told to everyone.",
]

OUTPUT_PATH = "/output/entry.txt"


def build_line():
    """Join the entry parts into one single line of text."""
    line = "".join(ENTRY_PARTS)
    return line.strip()


def main():
    """Write the entry line to the output file, creating dirs."""
    line = build_line()
    if not 1 <= len(line) <= 200:
        raise ValueError("entry line must be 1-200 characters")
    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
