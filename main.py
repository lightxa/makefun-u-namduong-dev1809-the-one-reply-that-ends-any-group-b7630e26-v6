"""One reply that ends any group chat entry."""

from pathlib import Path

ENTRY = (
    "Congrats, this chat is now a 9 a.m. calendar invite called "
    "'Say That Live.' Cameras on, attendance mandatory, screenshots banned."
)


def validate(entry: str) -> None:
    if len(entry.split()) > 25 or len(entry) > 280 or "\n" in entry:
        raise ValueError("Reply must be one line, at most 25 words and 280 characters")


def main() -> None:
    validate(ENTRY)
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(len(ENTRY.split()), len(ENTRY))


if __name__ == "__main__":
    main()
