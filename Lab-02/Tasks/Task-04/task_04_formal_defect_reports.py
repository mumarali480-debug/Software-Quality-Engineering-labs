"""Lab 02 - Task 4: Write Formal Defect Reports.

Source: STQA_Lab_Manual_02.pdf, page 6; report fields on page 3.
Added Python reporting support for the manual task; no PDF solution is supplied.

Convert your classified observations into CSV and JSON reports, asking for
missing context. No sample PDF defect is presented as a newly observed result.
CSV output can be opened in Excel or imported into Google Sheets.
"""

import argparse
import csv
import json
from datetime import datetime
from pathlib import Path


FIELDS = ["Bug ID", "Observation ID", "Title", "Module", "Account", "Environment",
          "Preconditions", "Steps to Reproduce", "Expected Result", "Actual Result",
          "Severity", "Priority", "Severity Reason", "Priority Reason", "Status", "Attachment"]


def ask(prompt, default=""):
    while True:
        suffix = f" [{default}]" if default else ""
        response = input(prompt + suffix + ": ").strip() or default
        if response:
            return response
        print("This report field is required.")


def main():
    results = Path(__file__).resolve().parents[2] / "Output" / "results"
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, help="Classified CSV; defaults to latest Task 3 file")
    parser.add_argument("--output-dir", type=Path, default=results)
    args = parser.parse_args()
    source = args.input
    if source is None:
        candidates = list(results.glob("classified_defects_*.csv"))
        if not candidates:
            parser.error("Run Task 3 first, or pass --input with a classified CSV.")
        source = max(candidates, key=lambda p: p.stat().st_mtime)
    with source.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        if not {"Is Defect", "Observation", "Severity", "Priority"}.issubset(reader.fieldnames or []):
            parser.error("The input is not a Task 3 classification file.")
        defects = [row for row in reader if row.get("Is Defect", "").casefold() == "yes"]
    if not defects:
        print("No observations were classified as defects. No formal reports were created.")
        return
    args.output_dir.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
    csv_path = args.output_dir / ("defect_reports_" + stamp + ".csv")
    json_path = csv_path.with_suffix(".json")
    environment = ask("Browser/version, operating system, and application build if known")
    reports = []
    for index, row in enumerate(defects, 1):
        print("\nObservation:", row["Observation"])
        report = {
            "Bug ID": f"BUG_{index:03d}", "Observation ID": row.get("ID", ""),
            "Title": ask("Short, specific title"), "Module": ask("Module", row.get("Area", "")),
            "Account": row.get("Account", ""), "Environment": environment,
            "Preconditions": ask("Preconditions", "Logged in as " + row.get("Account", "the test account")),
            "Steps to Reproduce": ask("Exact numbered steps; separate steps with semicolons", row.get("Steps to Reproduce", "")),
            "Expected Result": ask("Expected result", row.get("Expected Result", "")),
            "Actual Result": row["Observation"], "Severity": row["Severity"], "Priority": row["Priority"],
            "Severity Reason": row.get("Severity Reason", ""), "Priority Reason": row.get("Priority Reason", ""),
            "Status": "New", "Attachment": row.get("Evidence", ""),
        }
        reports.append(report)
        with csv_path.open("w", encoding="utf-8-sig", newline="") as stream:
            writer = csv.DictWriter(stream, fieldnames=FIELDS)
            writer.writeheader()
            writer.writerows(reports)
        json_path.write_text(json.dumps(reports, indent=2), encoding="utf-8")
    print("\nReports:", csv_path)
    print("JSON:", json_path)
    print("Review every report and attach the actual evidence before submission.")


if __name__ == "__main__":
    main()
