import pytest

from src.log_reader import read_log_file


def test_read_existing_log_file():
    lines = read_log_file("data/sample_logs.txt")

    assert len(lines) > 0


def test_read_missing_log_file():
    with pytest.raises(FileNotFoundError):
        read_log_file("data/file_tidak_ada.txt")