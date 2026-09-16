def analyze_logs(logs):
    total_logs = len(logs)

    successful_login = 0
    failed_login = 0
    unique_ips = set()
    failed_by_ip = {}

    for log in logs:
        status = log["status"]
        ip_address = log["ip_address"]

        unique_ips.add(ip_address)

        if status == "SUCCESS":
            successful_login += 1

        elif status == "FAILED":
            failed_login += 1

            if ip_address not in failed_by_ip:
                failed_by_ip[ip_address] = 0

            failed_by_ip[ip_address] += 1

    return {
        "total_logs": total_logs,
        "successful_login": successful_login,
        "failed_login": failed_login,
        "unique_ip": len(unique_ips),
        "failed_by_ip": failed_by_ip
    }

def get_top_failed_ips(failed_by_ip, limit=10):
    sorted_ips = sorted(
        failed_by_ip.items(),
        key=lambda item: item[1],
        reverse=True
    )

    return sorted_ips[:limit]