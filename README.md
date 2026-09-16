# Security Log Analyzer

# Project Overview
Security Log Analyzer adalah aplikasi Python sederhana untuk membaca dan menganalisis security log aktivitas login.

Aplikasi menganalisis status login, menghitung failed login berdasarkan IP address, mengidentifikasi IP yang mencapai threshold tertentu, dan menghasilkan report untuk membantu proses initial security investigation.

## Problem
Security log dapat berisi banyak aktivitas login sehingga pemeriksaan secara manual dapat memakan waktu dan sulit dilakukan secara konsisten.

Diperlukan proses otomatis untuk membantu mengidentifikasi pola failed login yang perlu diperhatikan berdasarkan IP address dan jumlah percobaan login yang gagal.

## Objective
Project ini bertujuan untuk:

- Membaca security log dari file.
- Menganalisis aktivitas SUCCESS dan FAILED login.
- Menghitung jumlah failed login berdasarkan IP address.
- Mengidentifikasi IP yang mencapai threshold failed login.
- Menghasilkan report analisis dan CSV report.
- Membantu proses initial investigation terhadap aktivitas login yang suspicious.

## Features
- Read security logs from TXT files.
- Parse raw log data into structured records.
- Analyze successful and failed login activity.
- Count failed login attempts by IP address.
- Detect suspicious IPs based on a configurable failed login threshold.
- Generate text-based security analysis reports.
- Export failed login analysis to CSV.
- Handle missing and invalid log data.
- Automated testing using Pytest.

## Workflow
Security Log
     ↓
Read
     ↓
Parse
     ↓
Analyze
     ↓
Detect
     ↓
Report
     ↓
CSV Export

## Technologies
- **Python** — application development and log analysis
- **Python Standard Library** — file handling, CSV export, and datetime processing
- **Pytest** — automated testing
- **VS Code** — development environment
- **Git** — version control
- **GitHub** — source code and portfolio repository

## Project Structure
security-log-analyzer/
│
├── data/
│   ├── sample_logs.txt
│   └── investigation_logs.txt
│
├── src/
│   ├── __init__.py
│   ├── log_reader.py
│   ├── log_parser.py
│   ├── analyzer.py
│   ├── detector.py
│   ├── report.py
│   └── csv_exporter.py
│
├── tests/
│   ├── test_log_reader.py
│   ├── test_log_parser.py
│   ├── test_analyzer.py
│   └── test_detector.py
│
├── output/
│   ├── analysis_report.txt
│   └── failed_login_report.csv
│
├── main.py
├── pytest.ini
├── requirements.txt
├── .gitignore
└── README.md

## Detection Rule
The analyzer uses a failed login threshold to identify suspicious IP addresses.

Example: FAILED_LOGIN_THRESHOLD = 5

Detection rule:
Failed Login < 5
→ NORMAL

Failed Login >= 5
→ SUSPICIOUS

A SUSPICIOUS status does not automatically indicate an attack. It is an initial indicator that the activity may require further investigation.

## Installation & Setup
1. Clone repository
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd security-log-analyzer

2. Create Virtual Environment
python -m venv .venv
3. Activate Virtual Environment
Windows PowerShell:
.venv\Scripts\Activate.ps1
4. Install Dependencies
pip install -r requirements.txt

## How to Run
Run the analyzer with:

in terminal: python main.py

The application will:
1. Read the security log.
2. Parse the log data.
3. Analyze login activity.
4. Detect suspicious IP addresses.
5. Generate an analysis report.
6. Export failed login results to CSV.
Output files:
output/
├── analysis_report.txt
└── failed_login_report.csv

## Example Result
After running the analyzer against the investigation log, the application generates 2 report 

1. an analysis report.
Example:

=== SECURITY LOG ANALYSIS REPORT ===
Analysis Time     : 2026-09-16 20:02:24
Total Log         : 10
Successful Login  : 4
Failed Login      : 6
Unique IP         : 4
Suspicious IP     : 1

=== SUSPICIOUS IP ===
192.168.10.50 - 5 failed login - SUSPICIOUS

=== TOP FAILED IP ===
192.168.10.50 - 5 failed login
192.168.10.30 - 1 failed login

2. CSV Output
ip_address,failed_login,status
192.168.10.21,0,NORMAL
192.168.10.30,1,NORMAL
192.168.10.50,5,SUSPICIOUS

## Limitations

This project is a simple rule-based security log analyzer and has several limitations:

- Detection is based only on failed login count per IP.
- The threshold does not prove malicious activity.
- The analyzer does not perform real-time monitoring.
- The analyzer does not perform automated incident response.
- The analyzer does not replace a SIEM or professional security monitoring platform.
- The log data used in this project is simulated for learning and portfolio purposes.

