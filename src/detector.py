FAILED_LOGIN_THRESHOLD = 5


def detect_suspicious_ips(failed_by_ip):
    suspicious_ips = {}

    for ip_address, failed_count in failed_by_ip.items():

        if failed_count >= FAILED_LOGIN_THRESHOLD:
            suspicious_ips[ip_address] = failed_count

    return suspicious_ips