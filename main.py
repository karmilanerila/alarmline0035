import os

LINE = (
    "I'm out of office for New Year's Day and committed to a fresh start, "
    "so congratulations — your email is the first thing I'm ignoring in 2027."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280
    assert LINE.count(".") == 1 and LINE.endswith(".")
    assert "out of office" in LINE and "New Year's Day" in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
