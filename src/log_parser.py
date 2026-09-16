def parse_log_line(line):
    parts = line.strip().split(",")

    if len(parts) != 4:
        raise ValueError("Invalid log format")

    timestamp, username, ip_address, status = parts

    if not timestamp or not username or not ip_address or not status:
        raise ValueError("Incomplete log data")

    return {
        "timestamp": timestamp,
        "username": username,
        "ip_address": ip_address,
        "status": status
    }