#!/usr/bin/env python3
"""Write the one line spoken to the alarm clock."""
import os

LINE = (
    "6:04 again? Batteries in March, a dusting in June, forgiveness for the blackout"
    " — you owe me nine minutes."
)


def main():
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert LINE.strip()
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    with open(path, encoding="utf-8") as f:
        assert f.read() == LINE


if __name__ == "__main__":
    main()
