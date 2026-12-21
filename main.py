import os

ENTRY_TEXT = "AI stocks outperform: every company on Earth is now a forced buyer of compute, but nobody is a forced buyer of Bitcoin."


def output_path():
    """Return where entry.txt belongs: $MAKEFUN_OUTPUT_DIR, else the cwd."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.getcwd()
    os.makedirs(output_dir, exist_ok=True)
    return os.path.join(output_dir, "entry.txt")


def main():
    assert 1 <= len(ENTRY_TEXT) <= 180
    with open(output_path(), "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
