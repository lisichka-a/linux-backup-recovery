import glob
import json
import os
import sys
from datetime import datetime
success_count = 0
failure_count = 0
deletion_count = 0
failure_details = []
health_failed = False
latest_success = None
log_file_path = sys.argv[1] if len(sys.argv) > 1 else "logs/backup.log"
try:
    with open(log_file_path, "r") as log_file:
        for line in log_file:
            line = line.strip()
            if "Backup created" in line and "successfully" in line:
                try:
                    timestamp = line.split(" at ", 1)[1].split(": ", 1)[0]
                    datetime.strptime(timestamp, "%Y-%m-%d_%H-%M-%S")
                    success_count += 1
                    latest_success = timestamp
                except (IndexError, ValueError):
                    print("WARNING: Skipping malformed success entry:", line)
            elif "Backup failed" in line:
                failure_count += 1
                failure_details.append(line)
            elif "Backup deleted" in line:
                deletion_count += 1

except FileNotFoundError:
    print(f"ERROR: Log file not found: {log_file_path}")
    sys.exit(1)

retained_count = len(glob.glob("backups/backup_*.tar.gz"))

report_lines = []
report_lines.append("=== BACKUP REPORT ===")
report_lines.append(f"Successful backups: {success_count}")
report_lines.append(f"Failed backups: {failure_count}")
report_lines.append(f"Retention deletions: {deletion_count}")
report_lines.append(f"Currently retained backups: {retained_count}")

report_lines.append("\n=== LATEST BACKUP STATUS ===")

age_hours = None
if latest_success is not None:
    backup_time = datetime.strptime(
        latest_success, "%Y-%m-%d_%H-%M-%S"
    )
    age = datetime.now() - backup_time
    age_hours = age.total_seconds() / 3600

    if age_hours < 0:
        report_lines.append("WARNING: Backup timestamp is in the future")
        health_failed = True

    elif age_hours > 24:
        report_lines.append(f"Hours since latest successful backup: {age_hours:.1f}")
        report_lines.append("Status: WARNING - Backup is older than 24 hours")
        health_failed = True
    else:
        report_lines.append(f"Hours since latest successful backup: {age_hours:.1f}")
        report_lines.append("Status: Recent")
else:
    report_lines.append("Latest successful backup: None")
    report_lines.append("Status: WARNING - No successful backups found")
    health_failed = True
report_lines.append("\n=== FAILURE DETAILS ===")

if failure_details:
    health_failed = True
    report_lines.extend(failure_details)
else:
    report_lines.append("No backup failures recorded.")

backup_report = {
    "successful_backups": success_count,
    "failed_backups": failure_count,
    "failure_details": failure_details,
    "retention_deletions": deletion_count,
    "retained_backups": retained_count,
    "latest_successful_backup": latest_success,
    "hours_since_latest_successful_backup": (
        round(age_hours, 1)
        if age_hours is not None and age_hours >= 0
        else None
    ),
    "health_status": "WARNING" if health_failed else "HEALTHY"
}

report_text = "\n".join(report_lines)

print(report_text)

os.makedirs("reports", exist_ok=True)

with open("reports/backup_report.txt", "w") as report_file:
    report_file.write(report_text + "\n")

with open("reports/backup_report.json", "w") as json_file:
    json.dump(backup_report, json_file, indent=4)
print("\nReport saved to reports/backup_report.txt")


if health_failed:
    sys.exit(1)

sys.exit(0)
