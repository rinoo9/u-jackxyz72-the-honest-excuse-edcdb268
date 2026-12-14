import os

ENTRY = (
    "Sorry — Monday's 'quick sync' ate Tuesday, Wednesday's doc had three "
    "owners and no author, and Thursday I found the file, FINAL_v7_REAL, "
    "hiding in a folder called Do Not Open."
)


def main():
    """Write the single-line entry where the judge expects to find it."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
