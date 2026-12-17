# Name: Md Rayees Ahmad
# Roll Number: RU-26-02341
# Unit: Unit 4 - File Handling & Introduction to NumPy
# Question Number: 4.2 - Structured Data ETL Pipeline (CSV -> JSON, XML & HTML)

import csv
import html
import json
import statistics
import xml.etree.ElementTree as ET
from collections import defaultdict
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
CSV_FILE = BASE_DIR / "records.csv"
JSON_FILE = BASE_DIR / "cleaned_records.json"
XML_FILE = BASE_DIR / "cleaned_records.xml"
HTML_FILE = BASE_DIR / "report.html"

THRESHOLD_SCORE = 75.0

SAMPLE_RECORDS = [
    ["101", "Md Rayees Ahmad", "Data Science", "91.5", "Pass"],
    ["102", "Muskan Kumari", "Data Science", "88.0", "Pass"],
    ["103", "Hamza Jawed", "AI & ML", "84.5", "Pass"],
    ["104", "Aarav Mehta", "CSE", "72.0", "Pass"],
    ["105", "Priya Nair", "Data Science", "79.0", "Pass"],
    ["106", "Rohan Das", "AI & ML", "64.5", "Pass"],
    ["107", "Sneha Verma", "CSE", "93.0", "Pass"],
    ["108", "Vikram Singh", "Data Science", "68.5", "Pass"],
    ["109", "Kavya Rao", "AI & ML", "86.0", "Pass"],
    ["110", "Ankit Kumar", "CSE", "77.5", "Pass"],
    ["111", "Isha Gupta", "Data Science", "82.0", "Pass"],
    ["112", "Kabir Sharma", "AI & ML", "59.0", "Pass"],
]


def create_sample_csv() -> None:
    with open(CSV_FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["ID", "Name", "Branch", "Score", "Status"])
        writer.writerows(SAMPLE_RECORDS)


def extract_csv() -> list[dict]:
    records = []
    with open(CSV_FILE, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            records.append({
                "ID": row["ID"].strip(),
                "Name": row["Name"].strip(),
                "Branch": row["Branch"].strip(),
                "Score": float(row["Score"]),
                "Status": row["Status"].strip(),
            })
    return records


def compute_stats(records: list[dict]) -> dict:
    scores = [r["Score"] for r in records]
    group_counts: dict[str, int] = defaultdict(int)
    for r in records:
        group_counts[r["Branch"]] += 1
    return {
        "total_records": len(records),
        "mean_score": round(statistics.mean(scores), 2),
        "min_score": min(scores),
        "max_score": max(scores),
        "count_per_branch": dict(sorted(group_counts.items())),
    }


def export_json(stats: dict, filtered: list[dict]) -> None:
    payload = {
        "threshold": THRESHOLD_SCORE,
        "summary_statistics": stats,
        "filtered_records": filtered,
    }
    with open(JSON_FILE, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2)


def export_xml(stats: dict, filtered: list[dict]) -> None:
    root = ET.Element("ETLReport", threshold=str(THRESHOLD_SCORE))
    summary = ET.SubElement(root, "Summary")
    ET.SubElement(summary, "TotalRecords").text = str(stats["total_records"])
    ET.SubElement(summary, "MeanScore").text = str(stats["mean_score"])
    ET.SubElement(summary, "MinScore").text = str(stats["min_score"])
    ET.SubElement(summary, "MaxScore").text = str(stats["max_score"])

    groups = ET.SubElement(summary, "CountPerBranch")
    for branch, count in stats["count_per_branch"].items():
        b_elem = ET.SubElement(groups, "Branch", name=branch)
        b_elem.text = str(count)

    recs_elem = ET.SubElement(root, "FilteredRecords")
    for r in filtered:
        rec = ET.SubElement(recs_elem, "Record", id=r["ID"])
        ET.SubElement(rec, "Name").text = r["Name"]
        ET.SubElement(rec, "Branch").text = r["Branch"]
        ET.SubElement(rec, "Score").text = str(r["Score"])
        ET.SubElement(rec, "Status").text = r["Status"]

    ET.indent(root, space="  ")
    tree = ET.ElementTree(root)
    tree.write(XML_FILE, encoding="utf-8", xml_declaration=True)


def export_html(stats: dict, filtered: list[dict]) -> None:
    rows_html = "\n".join(
        f"<tr><td>{html.escape(r['ID'])}</td><td>{html.escape(r['Name'])}</td>"
        f"<td>{html.escape(r['Branch'])}</td><td>{r['Score']:.1f}</td>"
        f"<td>{html.escape(r['Status'])}</td></tr>"
        for r in filtered
    )
    branch_items = ", ".join(f"{b}: {c}" for b, c in stats["count_per_branch"].items())
    page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>ETL Pipeline Report</title>
<style>
  body {{ font-family: Arial, sans-serif; margin: 32px; background: #f8fafc; color: #1e293b; }}
  h1 {{ color: #0f172a; margin-bottom: 6px; }}
  .stats {{ background: #e2e8f0; padding: 14px 18px; border-radius: 8px; margin: 16px 0 24px; }}
  table {{ width: 100%; border-collapse: collapse; background: #ffffff; }}
  th, td {{ padding: 10px 14px; border: 1px solid #cbd5e1; text-align: left; }}
  th {{ background: #1e3a8a; color: #ffffff; }}
  tr:nth-child(even) {{ background: #f1f5f9; }}
</style>
</head>
<body>
  <h1>Structured Data ETL Report</h1>
  <p>Filtered records with Score &ge; {THRESHOLD_SCORE:.1f}</p>
  <div class="stats">
    <strong>Total Records:</strong> {stats['total_records']} |
    <strong>Mean Score:</strong> {stats['mean_score']} |
    <strong>Min:</strong> {stats['min_score']} |
    <strong>Max:</strong> {stats['max_score']}<br>
    <strong>Branch Counts:</strong> {html.escape(branch_items)}
  </div>
  <table>
    <thead>
      <tr><th>ID</th><th>Name</th><th>Branch</th><th>Score</th><th>Status</th></tr>
    </thead>
    <tbody>
      {rows_html}
    </tbody>
  </table>
</body>
</html>
"""
    with open(HTML_FILE, "w", encoding="utf-8") as f:
        f.write(page)


def main() -> None:
    create_sample_csv()
    records = extract_csv()
    stats = compute_stats(records)
    filtered = [r for r in records if r["Score"] >= THRESHOLD_SCORE]

    export_json(stats, filtered)
    export_xml(stats, filtered)
    export_html(stats, filtered)
    print(f"ETL completed: {len(filtered)}/{len(records)} records exported to JSON, XML, and HTML.")


if __name__ == "__main__":
    main()
