from pathlib import Path

ENTRY_TEXT = "This year was a gripping rerun: I tripped over the same rake twelve times, then blamed the rake for poor character development."


def main() -> None:
    """Write the one-line year review to /output/entry.txt."""
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(f"{ENTRY_TEXT}\n", encoding="utf-8")


if __name__ == "__main__":
    main()
