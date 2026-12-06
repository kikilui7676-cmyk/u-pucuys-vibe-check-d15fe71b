"""Vibe Check entry: one line naming the vibe this codebase gives off.

The whole repository exists to produce a single sentence; this module
writes exactly that sentence to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""

import os

ENTRY = "My codebase hired a limousine to drive one sentence across the street to entry.txt."


def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # One sentence, one line: no trailing newline, exactly ENTRY.
    assert "\n" not in ENTRY
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
