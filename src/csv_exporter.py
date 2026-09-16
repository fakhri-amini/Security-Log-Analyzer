import csv


def export_failed_login_report(failed_by_ip, suspicious_ips, output_file):
    with open(output_file, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        writer.writerow([
            "ip_address",
            "failed_login",
            "status"
        ])

        for ip_address, failed_count in failed_by_ip.items():

            if ip_address in suspicious_ips:
                status = "SUSPICIOUS"
            else:
                status = "NORMAL"

            writer.writerow([
                ip_address,
                failed_count,
                status
            ])