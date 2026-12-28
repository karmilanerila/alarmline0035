#!/usr/bin/env python3
"""Write the one bargaining line said to the alarm clock at dawn."""
import os

LINE = "I fed you batteries in March, carried you through May's blackout, dusted you Sundays — nine silent minutes, that's your rent."


def main():
    assert 1 <= len(LINE) <= 160 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(len(LINE))


if __name__ == "__main__":
    main()
