"""Write the alarm-clock one-liner entry to /output/entry.txt."""

import os

LINE = "Snooze me nine minutes and be my alibi — at work I was up at six, meditating."


def main():
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
