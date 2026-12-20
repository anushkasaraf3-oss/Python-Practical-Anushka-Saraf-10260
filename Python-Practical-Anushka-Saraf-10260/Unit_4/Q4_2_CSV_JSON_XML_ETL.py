# Name: Anushka Saraf
# Roll Number: 10260
# Unit: 4
# Question Number: 4.2
# Structured Data ETL Pipeline (CSV -> JSON, XML & HTML)

import csv
import json
import statistics
import xml.etree.ElementTree as ET
from html import escape
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
CSV_FILE = BASE_DIR / "students.csv"
JSON_FILE = BASE_DIR / "students_cleaned.json"
XML_FILE = BASE_DIR / "students_cleaned.xml"
HTML_FILE = BASE_DIR / "students_report.html"

SAMPLE_DATA = [
    ["ID", "Name", "Branch", "Score", "Status"],
    ["101", "Aarav", "CSE", "86", "Pass"],
    ["102", "Diya", "IT", "91", "Pass"],
    ["103", "Kabir", "CSE", "72", "Pass"],
    ["104", "Meera", "ECE", "64", "Pass"],
    ["105", "Rohan", "IT", "48", "Fail"],
    ["106", "Isha", "CSE", "95", "Pass"],
    ["107", "Vivaan", "ECE", "78", "Pass"],
    ["108", "Anaya", "IT", "88", "Pass"],
    ["109", "Arjun", "CSE", "55", "Pass"],
    ["110", "Sara", "ECE", "82", "Pass"],
]

def main():
    # Create the input CSV file with at least 10 records.
    with open(CSV_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerows(SAMPLE_DATA)

    with open(CSV_FILE, "r", newline="", encoding="utf-8") as file:
        records = list(csv.DictReader(file))

    scores = [float(row["Score"]) for row in records]
    print("===== SUMMARY STATISTICS =====")
    print(f"Mean score: {statistics.mean(scores):.2f}")
    print(f"Minimum score: {min(scores):.2f}")
    print(f"Maximum score: {max(scores):.2f}")
    print("Count per branch:")
    for branch in sorted({row["Branch"] for row in records}):
        print(branch, sum(row["Branch"] == branch for row in records))

    # Keep students whose score is at least 60.
    cleaned = [row for row in records if float(row["Score"]) >= 60]

    with open(JSON_FILE, "w", encoding="utf-8") as file:
        json.dump(cleaned, file, indent=4)

    root = ET.Element("Students")
    for row in cleaned:
        student = ET.SubElement(root, "Student")
        for key, value in row.items():
            ET.SubElement(student, key).text = value
    ET.indent(root, space="  ")
    ET.ElementTree(root).write(XML_FILE, encoding="utf-8", xml_declaration=True)

    table_rows = "\n".join(
        "<tr>" + "".join(f"<td>{escape(str(row[key]))}</td>" for key in row) + "</tr>"
        for row in cleaned
    )
    headers = "".join(f"<th>{escape(key)}</th>" for key in cleaned[0])
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Student Performance Report</title>
<style>
body {{ font-family: Arial, sans-serif; margin: 30px; background: #f4f7fb; }}
h1 {{ color: #17365d; }}
table {{ border-collapse: collapse; width: 100%; background: white; }}
th, td {{ border: 1px solid #bbb; padding: 10px; text-align: left; }}
th {{ background: #17365d; color: white; }}
tr:nth-child(even) {{ background: #eaf0f7; }}
</style>
</head>
<body>
<h1>Student Performance Report</h1>
<p>Students with score 60 or above: {len(cleaned)}</p>
<table><thead><tr>{headers}</tr></thead><tbody>{table_rows}</tbody></table>
</body>
</html>"""
    HTML_FILE.write_text(html, encoding="utf-8")

    print(f"\nRecords exported (score >= 60): {len(cleaned)}")
    print("Created:", CSV_FILE.name, JSON_FILE.name, XML_FILE.name, HTML_FILE.name)

if __name__ == "__main__":
    main()
