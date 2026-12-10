"""Famous Last Words Before Prod Breaks — one-line entry."""
from pathlib import Path


def load_line() -> str:
    path = Path(__file__).with_name("entry.txt")
    return path.read_text(encoding="utf-8").strip()


def validate(line: str) -> str:
    assert line and "\n" not in line, "entry must be one line"
    assert len(line) <= 140, "entry exceeds 140 characters"
    return line


def main() -> None:
    print(validate(load_line()))


if __name__ == "__main__":
    main()
