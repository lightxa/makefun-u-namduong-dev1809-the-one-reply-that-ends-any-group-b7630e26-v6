"""Write the group chat entry to the output file."""

from pathlib import Path

OUTPUT_DIR = Path("/output")
OUTPUT_FILE = OUTPUT_DIR / "entry.txt"

# The single line that ends the argument by moving it from typing to talking.
ENTRY = (
    "Congrats, this chat is now a 9 a.m. calendar invite called "
    "'Say That Live.' Cameras on, attendance mandatory, screenshots banned."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 280:
        raise ValueError(f"Entry length {len(ENTRY)} is out of range")
    if len(ENTRY.split()) > 25:
        raise ValueError(f"Entry has {len(ENTRY.split())} words, over the limit")

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
