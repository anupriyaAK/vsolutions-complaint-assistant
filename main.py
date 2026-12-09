from pathlib import Path

from readers import read_document
from llm_processor import extract_complaint_data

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

    print("Welcome to the VSolutions Complaint Processing Assistant!")

    data_folder = project_folder / "data"

    complaint_files = sorted(
        path
        for path in data_folder.iterdir()
        if path.is_file() and path.suffix.lower() in SUPPORTED_EXTENSIONS
    )

    if not complaint_files:
        print("\nNo TXT or PDF complaint files were found in the data folder.")
        return

    print(f"\nFound {len(complaint_files)} complaint file(s).")

    successful_count = 0
    failed_count = 0

    for complaint_file in complaint_files:
        print("\n" + "=" * 60)
        print(f"Reading file: {complaint_file.name}")

        try:
            complaint_text = read_document(complaint_file)
            print("File read successfully. Sending to Gemini...")

            complaint_data = extract_complaint_data(complaint_text)
            if complaint_data is None:
                raise ValueError("Gemini did not return valid structured data.")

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

            successful_count += 1

        except Exception as error:
            print(f"\nCould not process {complaint_file.name}: {error}")
            failed_count += 1

    print("\n" + "=" * 60)
    print("BATCH PROCESSING COMPLETE")
    print(f"Total files: {len(complaint_files)}")
    print(f"Successfully processed: {successful_count}")
    print(f"Failed: {failed_count}")


if __name__ == "__main__":
    main()