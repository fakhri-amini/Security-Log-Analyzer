from src.log_reader import read_log_file
from src.log_parser import parse_log_line
from src.analyzer import analyze_logs, get_top_failed_ips
from src.detector import detect_suspicious_ips
from src.report import generate_report
from src.csv_exporter import export_failed_login_report


LOG_FILE = "data/investigation_logs.txt"
REPORT_FILE = "output/analysis_report.txt"
CSV_FILE = "output/failed_login_report.csv"


def main():
    # 1. Read log
    lines = read_log_file(LOG_FILE)

    # 2. Parse log
    logs = []

    for line in lines:
        logs.append(parse_log_line(line))

    # 3. Analyze log
    analysis_result = analyze_logs(logs)

    # 4. Detect suspicious IP
    suspicious_ips = detect_suspicious_ips(
        analysis_result["failed_by_ip"]
    )

    # 5. Get top failed IP
    top_failed_ips = get_top_failed_ips(
        analysis_result["failed_by_ip"]
    )

    # 6. Generate report
    report = generate_report(
        analysis_result,
        suspicious_ips,
        top_failed_ips
    )

    # 7. Save report
    with open(REPORT_FILE, "w", encoding="utf-8") as file:
        file.write(report)

    # 8. Export CSV
    export_failed_login_report(
        analysis_result["failed_by_ip"],
        suspicious_ips,
        CSV_FILE
    )

    print("Analysis completed.")
    print(f"Report saved to: {REPORT_FILE}")
    print(f"CSV saved to: {CSV_FILE}")


if __name__ == "__main__":
    main()