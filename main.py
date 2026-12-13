import logging
import time
from pathlib import Path

from readers import read_document
from llm_processor import extract_complaint_data
from email_generator import generate_customer_email
from summary_generator import generate_case_summary
from report_writer import write_final_report


SUPPORTED_EXTENSIONS = {".txt", ".pdf"}


def main():
    project_folder = Path(__file__).resolve().parent

    folders = [
        "data",
        "output/structured_data",
        "output/customer_emails",
        "output/case_summaries",
        "logs",
        "tests",
    ]

    for folder_name in folders:
        folder_path = project_folder / folder_name
        folder_path.mkdir(parents=True, exist_ok=True)

    logging.basicConfig(
        filename=project_folder / "logs" / "app.log",
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(message)s",
        encoding="utf-8",
    )
    logging.info("Batch processing started")

    print("Welcome to the VSolutions Complaint Processing Assistant!")

    data_folder = project_folder / "data"

    complaint_files = sorted(
        path
        for path in data_folder.iterdir()
        if path.is_file() and path.suffix.lower() in SUPPORTED_EXTENSIONS
    )

    if not complaint_files:
        print("\nNo TXT or PDF complaint files were found in the data folder.")
        logging.warning("No TXT or PDF complaint files found in data folder")
        return

    print(f"\nFound {len(complaint_files)} complaint file(s).")
    logging.info("Found %d complaint file(s)", len(complaint_files))

    successful_count = 0
    failed_count = 0
    report_rows = []

    for complaint_file in complaint_files:
        print("\n" + "=" * 60)
        print(f"Reading file: {complaint_file.name}")
        logging.info("Processing started: %s", complaint_file.name)

        try:
            complaint_text = read_document(complaint_file)
            print("File read successfully. Sending to Gemini...")
            logging.info("File read successfully: %s", complaint_file.name)

            complaint_data = extract_complaint_data(complaint_text)
            if complaint_data is None:
                raise ValueError("Gemini did not return valid structured data.")
            logging.info("Structured data extracted: %s", complaint_file.name)

            output_path = (
                project_folder
                / "output"
                / "structured_data"
                / f"{complaint_file.stem}.json"
            )
            output_path.write_text(
                complaint_data.model_dump_json(indent=2), encoding="utf-8"
            )
            print(f"Saved: {output_path.name}")

            print("Generating customer email...")
            email_text = generate_customer_email(complaint_data)
            email_path = (
                project_folder
                / "output"
                / "customer_emails"
                / f"{complaint_file.stem}_email.txt"
            )
            email_path.write_text(email_text, encoding="utf-8")
            print(f"Saved: {email_path.name}")
            logging.info("Customer email saved: %s", email_path.name)

            print("Generating case summary...")
            summary_text = generate_case_summary(complaint_data)
            summary_path = (
                project_folder
                / "output"
                / "case_summaries"
                / f"{complaint_file.stem}_summary.txt"
            )
            summary_path.write_text(summary_text, encoding="utf-8")
            print(f"Saved: {summary_path.name}")
            logging.info("Case summary saved: %s", summary_path.name)

            row = complaint_data.model_dump()
            row["source_file"] = complaint_file.name
            row["email_file"] = email_path.name
            row["summary_file"] = summary_path.name
            report_rows.append(row)

            successful_count += 1
            logging.info("Processing completed: %s", complaint_file.name)

        except Exception as error:
            print(f"\nCould not process {complaint_file.name}: {error}")
            logging.error("Failed to process %s: %s", complaint_file.name, error)
            failed_count += 1

        print("Waiting 15 seconds to stay within the API rate limit...")
        time.sleep(15)

    report_path = project_folder / "output" / "final_report.csv"
    write_final_report(report_rows, report_path)
    print(f"\nFinal report saved: {report_path.name}")
    logging.info("Final report saved: %s", report_path.name)

    print("\n" + "=" * 60)
    print("BATCH PROCESSING COMPLETE")
    print(f"Total files: {len(complaint_files)}")
    print(f"Successfully processed: {successful_count}")
    print(f"Failed: {failed_count}")
    logging.info(
        "Batch complete. Total: %d, Successful: %d, Failed: %d",
        len(complaint_files),
        successful_count,
        failed_count,
    )


if __name__ == "__main__":
    main()