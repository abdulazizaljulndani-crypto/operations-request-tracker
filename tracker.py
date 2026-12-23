#!/usr/bin/env python3
"""
Operations Request Tracker
--------------------------
Reads customer/operations requests from a CSV file, flags overdue and
urgent items, and writes a daily summary report.

Built as a personal automation project to replace manual spreadsheet
checking: instead of scanning rows by eye, the script classifies every
request and highlights what needs attention first.
"""

import csv
from collections import Counter
from datetime import date, datetime
from pathlib import Path

BASE = Path(__file__).parent
INPUT_FILE = BASE / "requests.csv"
OUTPUT_FILE = BASE / "output" / "daily_report.txt"

# A request counts as overdue if it is still open after this many days.
OVERDUE_AFTER_DAYS = 2
PRIORITY_ORDER = {"Urgent": 0, "High": 1, "Normal": 2}


def load_requests(path):
    with path.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def days_open(request, today):
    received = datetime.strptime(request["received"], "%Y-%m-%d").date()
    return (today - received).days


def needs_attention(request, today):
    if request["status"] == "Closed":
        return False
    return (
        request["priority"] == "Urgent"
        or days_open(request, today) > OVERDUE_AFTER_DAYS
    )


def build_report(requests, today):
    open_requests = [r for r in requests if r["status"] != "Closed"]
    attention = sorted(
        (r for r in requests if needs_attention(r, today)),
        key=lambda r: (PRIORITY_ORDER[r["priority"]], r["received"]),
    )
    by_status = Counter(r["status"] for r in requests)
    by_channel = Counter(r["channel"] for r in requests)

    lines = [
        "Operations Daily Summary",
        f"Date: {today.isoformat()}",
        "=" * 40,
        f"Total requests: {len(requests)}",
        f"Open / in progress: {len(open_requests)}",
        f"Closed: {by_status.get('Closed', 0)}",
        "",
        "By channel:",
    ]
    lines += [f"  {channel}: {count}" for channel, count in by_channel.items()]
    lines += ["", "Needs attention first (urgent or overdue):"]
    if attention:
        for r in attention:
            lines.append(
                f"  [{r['priority']}] {r['id']} - {r['customer']}: "
                f"{r['subject']} ({days_open(r, today)} days open, {r['status']})"
            )
    else:
        lines.append("  Nothing urgent or overdue. Good work!")
    lines.append("")
    return "\n".join(lines)


def main():
    today = date.today()
    requests = load_requests(INPUT_FILE)
    report = build_report(requests, today)
    OUTPUT_FILE.parent.mkdir(exist_ok=True)
    OUTPUT_FILE.write_text(report, encoding="utf-8")
    print(report)
    print(f"Report saved to: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
