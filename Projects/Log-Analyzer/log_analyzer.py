import re
import sys
from datetime import datetime

if len(sys.argv) < 2:
    print("[!] Error: You must provide a log file to analyze.")
    print("    Usage: python3 log_analyzer.py <your_log_file.txt>")
    sys.exit(1)

log_file = sys.argv[1]
report_file = "security_report.txt"

failed_attempts_dict = {}
total_failures = 0

try:
    with open(log_file, "r") as file:
        for line in file:
            if "Failed password" in line:
                ip_pattern = r"\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}"
                match = re.search(ip_pattern, line)
                if match:
                    ip = match.group()
                    total_failures += 1
                    
                    if ip in failed_attempts_dict:
                        failed_attempts_dict[ip] += 1
                    else:
                        failed_attempts_dict[ip] = 1
                    
except FileNotFoundError:
    print(f"[!] Error: The file '{log_file}' does not exist.")
    sys.exit(1)

report_content = []
report_content.append("=" * 40)
report_content.append("         AUTOMATED SECURITY REPORT")
report_content.append("=" * 40)
report_content.append(f"Scan Timestamp: {datetime.now()}")
report_content.append(f"File Analyzed: {log_file}")
report_content.append(f"Total Failed Logins: {total_failures}")
report_content.append("-" * 40)
report_content.append("Attacker IPs and Individual Attempt Counts:")

for ip, count in failed_attempts_dict.items():
    report_content.append(f"  [!] IP: {ip} | Failed Attempts: {count}")

report_content.append("=" * 40)

final_report = "\n".join(report_content)

print(final_report)

with open(report_file, "w") as report:
    report.write(final_report)

print(f"\n[+] Success! Report automatically saved to '{report_file}'")
