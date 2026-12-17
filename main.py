"""Write the one-more-dependency excuse to /output/entry.txt."""

import os

LINE = (
    "I just need one more dependency: a tiny package whose only job "
    "is explaining why the other 400 are there."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
