"""Load-Bearing Excuse entry.

Writes the one-line entry to /output/entry.txt (UTF-8, trailing newline),
falling back to ./output/entry.txt when /output is not writable.
"""

from pathlib import Path

ENTRY = (
    "I made the error handler fake success as order 999999 to pass one test; "
    "the warehouse built its manual-review queue around that ID for 400 orders "
    "a day, so telling the truth would delete them."
)


def write_entry(target: Path) -> Path:
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY + "\n", encoding="utf-8")
    return target


def main() -> Path:
    try:
        return write_entry(Path("/output/entry.txt"))
    except OSError:
        return write_entry(Path("output/entry.txt"))


if __name__ == "__main__":
    main()
