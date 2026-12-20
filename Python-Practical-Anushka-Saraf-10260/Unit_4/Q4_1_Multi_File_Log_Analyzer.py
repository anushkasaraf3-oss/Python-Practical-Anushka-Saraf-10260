# Name: Anushka Saraf
# Roll Number: 10260
# Unit: 4
# Question Number: 4.1
# Multi-File Log Analyzer & Report Generator

from collections import Counter
from datetime import datetime
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
LOG_FILE = BASE_DIR / "server.log"
REPORT_FILE = BASE_DIR / "report.txt"
AUDIT_FILE = BASE_DIR / "audit.txt"

sample_logs = [
    "2026-12-01 09:00:00 INFO Server started successfully",
    "2026-12-01 09:05:00 INFO User login completed",
    "2026-12-01 09:07:00 WARNING High memory usage detected",
    "2026-12-01 09:10:00 ERROR Database connection failed",
    "2026-12-01 09:12:00 INFO Retrying database connection",
    "2026-12-01 09:15:00 INFO Database connection restored",
    "2026-12-01 09:20:00 WARNING CPU usage is high",
    "2026-12-01 09:25:00 INFO Backup process started",
    "2026-12-01 09:30:00 INFO Backup process completed",
    "2026-12-01 09:35:00 ERROR File permission denied",
    "2026-12-01 09:40:00 INFO User logout completed",
    "2026-12-01 09:45:00 WARNING Disk space is low",
    "2026-12-01 09:50:00 INFO Cleanup process started",
    "2026-12-01 09:55:00 INFO Cleanup process completed",
    "2026-12-01 10:00:00 ERROR Network timeout occurred",
    "2026-12-01 10:05:00 INFO Network service restarted",
    "2026-12-01 10:10:00 INFO Health check passed",
    "2026-12-01 10:15:00 WARNING Slow response detected",
    "2026-12-01 10:20:00 INFO Server monitoring active",
    "2026-12-01 10:25:00 ERROR Authentication service unavailable",
]

def main():
    # Write mode: create a fresh sample log file.
    with open(LOG_FILE, "w", encoding="utf-8") as file:
        file.write("\n".join(sample_logs) + "\n")

    # Read mode: analyze the generated log file.
    with open(LOG_FILE, "r", encoding="utf-8") as file:
        lines = file.readlines()

    severity_counts = {"INFO": 0, "WARNING": 0, "ERROR": 0}
    words = []
    characters = 0
    for line in lines:
        characters += len(line)
        parts = line.split()
        if len(parts) >= 3 and parts[2] in severity_counts:
            severity_counts[parts[2]] += 1
        words.extend(word.strip(".,:;!?()[]{}").lower() for word in parts)

    common_words = Counter(word for word in words if word).most_common(5)
    report = [
        "SERVER LOG ANALYSIS REPORT",
        "==========================",
        f"Total lines: {len(lines)}",
        f"Total words: {len(words)}",
        f"Total characters: {characters}",
        f"INFO entries: {severity_counts['INFO']}",
        f"WARNING entries: {severity_counts['WARNING']}",
        f"ERROR entries: {severity_counts['ERROR']}",
        "",
        "Top 5 frequent words:",
    ]
    report.extend(f"{word}: {count}" for word, count in common_words)

    with open(REPORT_FILE, "w", encoding="utf-8") as file:
        file.write("\n".join(report) + "\n")

    # Append mode: keep a record of each program execution.
    with open(AUDIT_FILE, "a", encoding="utf-8") as file:
        file.write(f"Analysis executed at {datetime.now():%Y-%m-%d %H:%M:%S}\n")

    print("\n".join(report))
    print(f"\nCreated: {LOG_FILE.name}, {REPORT_FILE.name}, {AUDIT_FILE.name}")

if __name__ == "__main__":
    main()
