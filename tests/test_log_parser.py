import pytest

from src.log_parser import parse_log_line


def test_parse_valid_log():
    line = "2026-09-01 08:01:23,admin,192.168.10.21,SUCCESS"

    result = parse_log_line(line)

    assert result["timestamp"] == "2026-09-01 08:01:23"
    assert result["username"] == "admin"
    assert result["ip_address"] == "192.168.10.21"
    assert result["status"] == "SUCCESS"


def test_parse_invalid_log_format():
    line = "2026-09-01 08:01:23,admin,SUCCESS"

    with pytest.raises(ValueError):
        parse_log_line(line)

def test_parse_log_with_empty_ip():
    line = "2026-09-01 08:01:23,admin,,FAILED"

    with pytest.raises(ValueError):
        parse_log_line(line)