import os

LINE = "LateAgain: Maya sends your boss an 8:47 excuse—download now, or she'll tell HR you snoozed 11 times."


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
