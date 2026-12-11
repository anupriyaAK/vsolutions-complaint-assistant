import csv
from pathlib import Path

REPORT_COLUMNS = [
    "source_file",
    "customer_name",
    "email",
    "phone_number",
    "complaint_category",
    "issue_description",
    "resolution_provided",
    "is_complaint",
    "escalation_required",
    "supporting_document_available",
    "case_status",
    "email_file",
    "summary_file",
]


def write_final_report(rows: list[dict], report_path: Path) -> None:
    with open(report_path, "w", newline="", encoding="utf-8") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=REPORT_COLUMNS)
        writer.writeheader()
        writer.writerows(rows)