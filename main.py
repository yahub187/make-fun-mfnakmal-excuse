"""Entry for make.fun: The Funniest Excuse for Skipping a Meeting.

Writes the one-line excuse to entry.txt in the output directory.
The grader supplies MAKEFUN_OUTPUT_DIR; /output is the fallback.
"""

import os

ENTRY_TEXT = "The deck is 87 slides and slide one says 'quick sync'. I've done the math: I'm out."
ENTRY_FILENAME = "entry.txt"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, ENTRY_FILENAME)
    with open(out_path, "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
