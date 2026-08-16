# 🛡️ Automated Security Log Analyzer

A lightweight, robust command-line tool written in Python to parse system authentication logs, detect failed login attempts, extract attacker IP addresses using Regular Expressions, and automatically generate structured security incident reports.

## 🚀 Features
* **Command-Line Interface (CLI):** Accepts target log files dynamically via system arguments (`sys.argv`).
* **Regex Pattern Matching:** Extracts IPv4 addresses precisely from unstructured log data.
* **Frequency Tracking:** Utilizes Python dictionaries to tally and track individual attack counts per unique IP address.
* **Automated Reporting:** Outputs a clear summary directly to the terminal and saves a formatted `security_report.txt` file locally.
* **Error Handling:** Gracefully handles missing files or improper command syntax.

---

## 📂 Project Structure
```text
Cybersecurity-Journey/
└── Projects/
    └── Log-Analyzer/
        ├── log_analyzer.py      # Main Python script
        ├── sample_logs.txt      # Sample authentication logs for testing
        └── security_report.txt  # Automatically generated incident report
🛠️ Prerequisites
>>> Python 3.x installed on your machine.

⚙️ How to Use & Roadmap :
1. Clone the repository:


git clone [https://github.com/ayushi4tech/Cybersecurity-Journey.git](https://github.com/ayushi4tech/Cybersecurity-Journey.git)
cd Cybersecurity-Journey/Projects/Log-Analyzer

Run the script with a sample log file:
