import os

WORD = "Overdraft"  # the verdict: it cost more than I had, and the bill came due after it ended


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # exactly one word, no trailing newline, so the file is byte-for-byte the verdict
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
