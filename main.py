"""Famous Last Words Before Prod Breaks — make.fun entry.

The whole program does one small, honest job: it reads the single line
stored beside this file and writes it, unchanged, to /output/entry.txt,
where the sealed scorer and the judge pick it up.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 140


def load_line() -> str:
    """Return the famous last words kept next to this script."""
    source = Path(__file__).with_name("entry.txt")
    return source.read_text(encoding="utf-8").strip()


def check_line(line: str) -> str:
    """Enforce the gate: one non-blank line of at most MAX_CHARS."""
    if not line:
        raise SystemExit("entry line is blank")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise SystemExit("entry line is over the character limit")
    if any(ord(ch) < 32 for ch in line):
        raise SystemExit("entry line holds a control character")
    return line


def deliver(line: str) -> Path:
    """Write the line to the output path the grader reads."""
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line, encoding="utf-8")
    return OUTPUT_PATH


def render() -> str:
    """Load, validate, and return the final line exactly as judged."""
    return check_line(load_line())


def main() -> None:
    line = render()
    deliver(line)
    print(line)


if __name__ == "__main__":
    main()
