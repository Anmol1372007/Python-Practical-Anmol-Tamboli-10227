
# Name: Anmol Tamboli
# Roll No: RU-25-10227
# Unit: 4
# Question No: 4.1 - Multi-File Log Analyzer

from collections import Counter
from datetime import datetime
import re

# Create sample server log file
logs = [
    "2026-12-20 09:00:00 INFO Server started successfully",
    "2026-12-20 09:05:00 INFO User login successful",
    "2026-12-20 09:10:00 WARNING High memory usage detected",
    "2026-12-20 09:15:00 ERROR Database connection failed",
    "2026-12-20 09:20:00 INFO Server request received",
    "2026-12-20 09:25:00 INFO User logout successful",
    "2026-12-20 09:30:00 WARNING Disk space is low",
    "2026-12-20 09:35:00 ERROR File not found",
    "2026-12-20 09:40:00 INFO Backup completed",
    "2026-12-20 09:45:00 INFO Server running normally",
    "2026-12-20 09:50:00 WARNING Slow network detected",
    "2026-12-20 09:55:00 ERROR Login failed",
    "2026-12-20 10:00:00 INFO New user registered",
    "2026-12-20 10:05:00 INFO Data saved successfully",
    "2026-12-20 10:10:00 WARNING CPU usage is high",
    "2026-12-20 10:15:00 ERROR Server request failed",
    "2026-12-20 10:20:00 INFO System updated",
    "2026-12-20 10:25:00 INFO Backup started",
    "2026-12-20 10:30:00 WARNING Memory usage is high",
    "2026-12-20 10:35:00 ERROR Database error occurred"
]

# Write mode: create server.log
with open("server.log", "w") as file:
    for line in logs:
        file.write(line + "\n")

# Read mode: read log file
with open("server.log", "r") as file:
    content = file.read()

lines = content.splitlines()
total_lines = len(lines)
total_words = len(content.split())
total_characters = len(content)

# Count severity levels
info_count = content.count("INFO")
warning_count = content.count("WARNING")
error_count = content.count("ERROR")

# Find top 5 frequent words
words = re.findall(r"[a-zA-Z]+", content.lower())
top_words = Counter(words).most_common(5)

# Create report
report = f"""
SERVER LOG ANALYSIS REPORT
--------------------------
Total Lines: {total_lines}
Total Words: {total_words}
Total Characters: {total_characters}

INFO Count: {info_count}
WARNING Count: {warning_count}
ERROR Count: {error_count}

Top 5 Frequent Words:
"""

for word, count in top_words:
    report += f"{word}: {count}\n"

# Write report.txt
with open("report.txt", "w") as file:
    file.write(report)

# Append execution time to audit.txt
with open("audit.txt", "a") as file:
    file.write("Executed at: " + str(datetime.now()) + "\n")

print(report)
print("Report saved in report.txt")
print("Execution time saved in audit.txt")
