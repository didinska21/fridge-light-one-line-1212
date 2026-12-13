"""One line from the fridge light at 3 a.m., witness to the anniversary cheesecake."""

import os

LINE = "I lit his wife's anniversary cheesecake at 3 a.m.; 'one slice won't show,' he whispered, planning to blame the twins — I dimmed so the camera missed nothing."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
