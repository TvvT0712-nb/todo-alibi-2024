"""Write the one-line entry for The 2024 TODO Alibi."""

import os

LINE = "Fixing my 2024 TODO starts with ticking 'I am not a robot' \u2014 and I refuse to lie."


def main() -> None:
    assert 1 <= len(LINE) <= 200
    assert LINE.strip()
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
