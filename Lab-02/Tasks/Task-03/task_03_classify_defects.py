"""Lab 02 - Task 3: Classify Each Defect.

Source: STQA_Lab_Manual_02.pdf, page 6.
Added Python support for manual classification, not extracted source code.

Read Task 2 observations, identify actual defects, select severity and priority,
and justify each in a sentence. The manual asks for at least five distinct
defects across the two target accounts. Human judgment supplies classifications.
"""

import argparse
import csv
from datetime import datetime
from pathlib import Path


def choose(prompt, options):
    while True:
        answer = input(prompt + " (" + "/".join(options) + "): ").strip()
        for option in options:
            if answer.casefold() == option.casefold():
                return option
        print("Please choose one of the listed values.")


def required_text(prompt):
    while True:
        value = input(prompt + ": ").strip()
        if value:
            return value
        print("Please enter a reason based on the observation.")


def main():
    results = Path(__file__).resolve().parents[2] / "Output" / "results"
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, help="Raw observations CSV; defaults to latest Task 2 file")
    parser.add_argument("--output-dir", type=Path, default=results)
    args = parser.parse_args()
    source = args.input
    if source is None:
        candidates = list(results.glob("raw_observations_*.csv"))
        if not candidates:
            parser.error("Run Task 2 first, or pass --input with your completed observation CSV.")
        source = max(candidates, key=lambda p: p.stat().st_mtime)
    with source.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        base_fields = reader.fieldnames or []
        if not {"ID", "Observation"}.issubset(base_fields):
            parser.error("Input must contain ID and Observation columns.")
        observations = list(reader)
    extras = ["Is Defect", "Severity", "Priority", "Severity Reason", "Priority Reason"]
    fields = base_fields + [key for key in extras if key not in base_fields]
    args.output_dir.mkdir(parents=True, exist_ok=True)
    output = args.output_dir / ("classified_defects_" + datetime.now().strftime("%Y%m%d_%H%M%S_%f") + ".csv")
    classified = []
    for observation in observations:
        if not observation.get("Observation", "").strip():
            continue  # Blank template rows are not observations.
        print("\n" + observation.get("ID", "") + ": " + observation["Observation"])
        record = dict(observation)
        record.update({key: "" for key in extras})
        record["Is Defect"] = choose("Is this a reproducible defect?", ["Yes", "No"])
        if record["Is Defect"] == "Yes":
            record["Severity"] = choose("Technical impact", ["Critical", "Major", "Minor", "Trivial"])
            record["Priority"] = choose("Business urgency", ["High", "Medium", "Low"])
            record["Severity Reason"] = required_text("One sentence explaining technical impact")
            record["Priority Reason"] = required_text("One sentence explaining business urgency")
        classified.append(record)
        # Save after each decision so earlier work survives an interrupted session.
        with output.open("w", encoding="utf-8-sig", newline="") as stream:
            writer = csv.DictWriter(stream, fieldnames=fields)
            writer.writeheader()
            writer.writerows(classified)
    count = sum(row["Is Defect"] == "Yes" for row in classified)
    if classified:
        print("\nSaved classifications:", output)
    else:
        print("No completed observations were found; no classifications were created.")
    print("Defects classified:", count)
    if count < 5:
        print("The manual asks for at least 5 distinct defects. Continue investigating; do not invent observations.")
    covered_accounts = {row.get("Account", "") for row in classified if row["Is Defect"] == "Yes"}
    missing_accounts = {"problem_user", "performance_glitch_user"} - covered_accounts
    if missing_accounts:
        print("Defect coverage still needs review for:", ", ".join(sorted(missing_accounts)))
        print("The source asks for coverage across both target accounts; timings alone are not automatically defects.")


if __name__ == "__main__":
    main()
