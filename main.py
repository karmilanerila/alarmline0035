#!/usr/bin/env python3
"""Write the recorded Visitor visit to /output/entry.txt."""
from pathlib import Path


def main() -> None:
    text = (Path(__file__).parent / "entry.txt").read_text(encoding="utf-8")
    assert 1 <= len(text.strip()) <= 1000, "entry must be 1..1000 characters"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
