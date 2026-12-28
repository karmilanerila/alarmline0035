"""Write the Monday alarm one-liner entry to /output/entry.txt."""

import os

LINE = "My 6:30 alarm entered witness protection after seeing my Monday calendar; I woke at 9:12 to 14 unread messages and my boss's one-word review: bold."


def main():
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
