"""The fridge light testifies about the 3 a.m. cheesecake raid.

It lit the anniversary cake, heard the whisper, watched the
twins get framed in advance, and chose the one act of
revenge available to a bulb: dimming for the camera.
"""

from pathlib import Path

SCENE = "I lit his wife's anniversary cheesecake at 3 a.m.; "
WHISPER = "'one slice won't show,' he whispered, planning "
FRAME = "to blame the twins — I dimmed so the camera missed nothing."
LINE = SCENE + WHISPER + FRAME

# Testimony delivered to the one path that matters.
TARGET = Path("/output/entry.txt")


def publish() -> None:
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    publish()
