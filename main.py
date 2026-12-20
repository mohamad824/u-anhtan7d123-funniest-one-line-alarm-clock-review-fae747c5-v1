import os

LINE = "I pressed snooze 9 times; it now sounds less like an alarm and more like a disappointed sponsor counting my failures."


def main():
    assert "\n" not in LINE and len(LINE) <= 140, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
