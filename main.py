"""Write the umbrella's one-line excuse to /output/entry.txt."""

import os

LINE = (
    "I didn't vanish, I quit: you only touched me when you were wet, "
    "left me dripping by the door, and blamed me when the wind flipped "
    "my ribs inside out \u2014 so I eloped with the taxi driver who picked me up."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
