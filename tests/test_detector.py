from src.detector import detect_suspicious_ips


def test_detect_suspicious_ips():
    failed_by_ip = {
        "192.168.10.21": 4,
        "192.168.10.30": 5,
        "192.168.10.50": 8
    }

    result = detect_suspicious_ips(failed_by_ip)

    assert "192.168.10.21" not in result
    assert result["192.168.10.30"] == 5
    assert result["192.168.10.50"] == 8