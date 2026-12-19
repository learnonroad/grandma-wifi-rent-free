"""Write the grandma one-liner entry to entry.txt."""

import os
from pathlib import Path

ENTRY_TEXT = (
    "Eat more, you look thin. Also, who is this Wi-Fi, and why does he live "
    "in your house rent-free?"
)


def write_entry(text: str) -> Path:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(text + "\n", encoding="utf-8")
    return target


def entry_text() -> str:
    return ENTRY_TEXT


def main() -> None:
    write_entry(entry_text())


if __name__ == "__main__":
    main()
