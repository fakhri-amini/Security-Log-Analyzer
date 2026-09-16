from src.analyzer import analyze_logs


def test_analyze_logs():
    logs = [
        {
            "timestamp": "2026-09-01 08:01:23",
            "username": "admin",
            "ip_address": "192.168.10.21",
            "status": "SUCCESS"
        },
        {
            "timestamp": "2026-09-01 08:02:11",
            "username": "admin",
            "ip_address": "192.168.10.21",
            "status": "FAILED"
        },
        {
            "timestamp": "2026-09-01 08:03:45",
            "username": "user1",
            "ip_address": "192.168.10.30",
            "status": "SUCCESS"
        },
        {
            "timestamp": "2026-09-01 08:04:12",
            "username": "admin",
            "ip_address": "192.168.10.50",
            "status": "FAILED"
        },
        {
            "timestamp": "2026-09-01 08:04:30",
            "username": "admin",
            "ip_address": "192.168.10.50",
            "status": "FAILED"
        }
    ]

    result = analyze_logs(logs)

    assert result["total_logs"] == 5
    assert result["successful_login"] == 2
    assert result["failed_login"] == 3
    assert result["unique_ip"] == 3
    assert result["failed_by_ip"]["192.168.10.21"] == 1
    assert result["failed_by_ip"]["192.168.10.50"] == 2

def test_analyze_empty_logs():
    logs = []

    result = analyze_logs(logs)

    assert result["total_logs"] == 0
    assert result["successful_login"] == 0
    assert result["failed_login"] == 0
    assert result["unique_ip"] == 0
    assert result["failed_by_ip"] == {}