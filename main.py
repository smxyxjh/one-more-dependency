"""One-line entry: the dependency joke."""

from pathlib import Path

MAX_CHARS = 280
OUTPUT_PATH = Path("/output/entry.txt")
LINE = "I just need one more dependency: a tiny package whose only job is explaining why the other 400 are there."


def check(text: str) -> str:
    assert text == text.strip() and "\n" not in text, "entry must be one clean line"
    assert len(text) <= MAX_CHARS, f"entry exceeds {MAX_CHARS} characters"
    return text


def main() -> None:
    entry = check(LINE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(entry + "\n", encoding="utf-8")
    print(entry)


if __name__ == "__main__":
    main()
