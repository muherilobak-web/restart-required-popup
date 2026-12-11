#!/usr/bin/env python3
"""Write the honest restart popup line to entry.txt."""

import os

LINE = (
    "We need to restart now to install your update. Your 3 hours of "
    "unsaved work, including the sentence you typed, and 40 tabs you "
    "cannot explain, will be lost for a slightly different blue."
)


def main():
    base = os.environ["MAKEFUN_OUTPUT_DIR"]
    out_dir = os.path.join(base, "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="ascii", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
