"""Gate checks for the one-line entry: 1-200 chars, one line, trailing newline."""

from main import ENTRY, write_entry


def test_entry_length_within_1_and_200():
    assert 1 <= len(ENTRY) <= 200


def test_entry_is_a_single_line():
    assert "\n" not in ENTRY
    assert "\r" not in ENTRY
    assert ENTRY == ENTRY.strip()


def test_written_file_is_utf8_one_line_with_trailing_newline(tmp_path):
    target = write_entry(tmp_path / "entry.txt")
    raw = target.read_bytes()
    text = raw.decode("utf-8")
    assert text.endswith("\n")
    assert not text.endswith("\n\n")
    lines = text.splitlines()
    assert len(lines) == 1
    assert lines[0] == ENTRY
    assert 1 <= len(lines[0]) <= 200
