from pathlib import Path

ENTRY = "Restart Required to Install Updates: we added a search bar for the search bar you already have, and you were one keystroke from saving. We waited."


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
