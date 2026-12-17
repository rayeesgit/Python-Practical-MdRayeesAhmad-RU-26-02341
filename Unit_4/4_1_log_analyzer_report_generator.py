# Name: Md Rayees Ahmad
# Roll Number: RU-26-02341
# Unit: Unit 4 - File Handling & Introduction to NumPy
# Question Number: 4.1 - Multi-File Log Analyzer & Report Generator

import re
from collections import Counter
from datetime import datetime
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
LOG_FILE = BASE_DIR / "server.log"
REPORT_FILE = BASE_DIR / "report.txt"
AUDIT_FILE = BASE_DIR / "audit.txt"

SAMPLE_LOGS = [
    "2026-12-18 09:00:01 [INFO] Server started successfully on port 8080",
    "2026-12-18 09:01:12 [INFO] Database connection pool initialized",
    "2026-12-18 09:02:45 [INFO] User login successful for admin",
    "2026-12-18 09:04:10 [WARNING] High memory usage detected on worker node",
    "2026-12-18 09:05:33 [INFO] API request processed for endpoint /students",
    "2026-12-18 09:06:21 [ERROR] Failed to fetch cache key session_9921",
    "2026-12-18 09:07:15 [INFO] Scheduled backup job started",
    "2026-12-18 09:08:40 [WARNING] Slow query detected on table enrollments",
    "2026-12-18 09:09:58 [INFO] Scheduled backup job completed",
    "2026-12-18 09:11:02 [ERROR] Database timeout while executing analytics query",
    "2026-12-18 09:12:14 [INFO] Retry connection to database succeeded",
    "2026-12-18 09:13:27 [INFO] API request processed for endpoint /grades",
    "2026-12-18 09:14:55 [WARNING] Disk usage crossed 80 percent threshold",
    "2026-12-18 09:16:08 [INFO] Log rotation scheduled for midnight",
    "2026-12-18 09:17:39 [ERROR] Unauthorized access attempt blocked from external IP",
    "2026-12-18 09:19:01 [INFO] User logout completed for admin",
    "2026-12-18 09:20:44 [INFO] Health check passed for all services",
    "2026-12-18 09:22:18 [WARNING] Response latency exceeded 500ms on /reports",
    "2026-12-18 09:23:50 [INFO] Cache warmed successfully for dashboard",
    "2026-12-18 09:25:05 [ERROR] Failed to send email notification due to SMTP error",
    "2026-12-18 09:26:30 [INFO] Email notification queued for retry",
    "2026-12-18 09:28:00 [INFO] Server operating normally",
]


def generate_sample_log() -> None:
    with open(LOG_FILE, "w", encoding="utf-8") as f:
        for line in SAMPLE_LOGS:
            f.write(line + "\n")


def analyze_logs() -> dict:
    total_lines = 0
    total_words = 0
    total_chars = 0
    severity_counts = Counter({"INFO": 0, "WARNING": 0, "ERROR": 0})
    word_counts = Counter()

    with open(LOG_FILE, "r", encoding="utf-8") as f:
        for line in f:
            total_lines += 1
            total_chars += len(line)
            tokens = line.split()
            total_words += len(tokens)

            for level in ("INFO", "WARNING", "ERROR"):
                if f"[{level}]" in line:
                    severity_counts[level] += 1

            # Extract message words (excluding timestamps and brackets)
            message_part = line.split("]", 1)[1] if "]" in line else line
            for w in re.findall(r"[A-Za-z]{3,}", message_part.lower()):
                word_counts[w] += 1

    return {
        "total_lines": total_lines,
        "total_words": total_words,
        "total_chars": total_chars,
        "severity_counts": severity_counts,
        "top_5_words": word_counts.most_common(5),
    }


def write_report(stats: dict) -> None:
    lines = [
        "=" * 54,
        "            SERVER LOG ANALYSIS REPORT",
        "=" * 54,
        f"Source File        : {LOG_FILE.name}",
        f"Total Lines        : {stats['total_lines']}",
        f"Total Words        : {stats['total_words']}",
        f"Total Characters   : {stats['total_chars']}",
        "-" * 54,
        "Severity Breakdown:",
        f"  INFO             : {stats['severity_counts']['INFO']}",
        f"  WARNING          : {stats['severity_counts']['WARNING']}",
        f"  ERROR            : {stats['severity_counts']['ERROR']}",
        "-" * 54,
        "Top 5 Most Frequent Words (in messages):",
    ]
    for word, count in stats["top_5_words"]:
        lines.append(f"  {word:<15} : {count}")
    lines.append("=" * 54)

    with open(REPORT_FILE, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")


def append_audit_log(stats: dict) -> None:
    ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    entry = (
        f"[{ts}] Analyzed {LOG_FILE.name} -> "
        f"{stats['total_lines']} lines | "
        f"INFO={stats['severity_counts']['INFO']}, "
        f"WARNING={stats['severity_counts']['WARNING']}, "
        f"ERROR={stats['severity_counts']['ERROR']}\n"
    )
    with open(AUDIT_FILE, "a", encoding="utf-8") as f:
        f.write(entry)


def main() -> None:
    generate_sample_log()
    stats = analyze_logs()
    write_report(stats)
    append_audit_log(stats)
    print(f"Generated {LOG_FILE.name}, {REPORT_FILE.name}, and updated {AUDIT_FILE.name}.")


if __name__ == "__main__":
    main()
