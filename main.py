import os

ENTRY = "My codebase is a single sentence that took a whole repository to say."


def main():
    if not 1 <= len(ENTRY) <= 199:
        raise ValueError("entry must be 1-199 characters, got %d" % len(ENTRY))
    if "\n" in ENTRY:
        raise ValueError("entry must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        raise RuntimeError("MAKEFUN_OUTPUT_DIR is not set")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    with open(path, "r", encoding="utf-8") as f:
        if f.read() != ENTRY + "\n":
            raise RuntimeError("entry.txt does not match ENTRY")


if __name__ == "__main__":
    main()
