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
```
🛠️ Prerequisites :
* Python 3.x installed on your machine.
  
⚙️ How to Use & User Manual

1. Clone the repository:

```
git clone https://github.com/ayushi4tech/Cybersecurity-Journey.git
cd Cybersecurity-Journey/Projects/Log-Analyzer
```
2. Run the script with a log file:
```
python3 log_analyzer.py <log_file.txt>
```
3. Open and view the generated report:

To view the report directly in your terminal, run:

```
cat security_report.txt
```
Or open it using a text editor like nano:

```
nano security_report.txt
```
(Press Ctrl + X to exit the viewer when you are done).

🗺️ Future Roadmap

[ ] Add support for parsing different log formats (e.g., Apache/Nginx web server logs).

[ ] Implement JSON export functionality for integration with SIEM tools.

[ ] Add automated severity scoring based on failed attempt thresholds.
