from datetime import datetime


def generate_report(analysis_result, suspicious_ips, top_failed_ips):
    analysis_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    report = []

    report.append("=== SECURITY LOG ANALYSIS REPORT ===")
    report.append(f"Analysis Time     : {analysis_time}")
    report.append(f"Total Log         : {analysis_result['total_logs']}")
    report.append(f"Successful Login  : {analysis_result['successful_login']}")
    report.append(f"Failed Login      : {analysis_result['failed_login']}")
    report.append(f"Unique IP         : {analysis_result['unique_ip']}")
    report.append(f"Suspicious IP     : {len(suspicious_ips)}")

    report.append("")
    report.append("=== SUSPICIOUS IP ===")

    if suspicious_ips:
        for ip_address, failed_count in suspicious_ips.items():
            report.append(
                f"{ip_address} - {failed_count} failed login - SUSPICIOUS"
            )
    else:
        report.append("No suspicious IP detected.")

    report.append("")
    report.append("=== TOP FAILED IP ===")

    for ip_address, failed_count in top_failed_ips:
        report.append(f"{ip_address} - {failed_count} failed login")

    return "\n".join(report)