"""Write the one-line entry to entry.txt inside MAKEFUN_OUTPUT_DIR.

No network, no other files read, deterministic output.
"""

import os
import stat

LINE = "We must restart now to install an update you will never notice, erasing your 40 unsaved tabs and your half-finished grant proposal mid-sentence, most of which you couldn't explain anyway."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="ascii", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
