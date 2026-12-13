# VSolutions Customer Complaint Processing Assistant

## Overview
This project reads customer complaint files (TXT and PDF), uses the Gemini API to extract structured data, and generates a customer email draft and an internal case summary for each complaint. Emails are generated only and are never sent. A consolidated CSV report is also produced.

## Setup
1. Create a virtual environment: `python -m venv .venv`
2. Activate it (Windows PowerShell): `.\.venv\Scripts\Activate.ps1`
3. Install the dependencies: `pip install -r requirements.txt`
4. Copy `.env.example` to `.env` and add your own key: `GEMINI_API_KEY=your_key_here`
5. Put the complaint files (TXT or PDF) in the data folder.
6. Run the project: `python main.py`

## Project Structure
- `main.py`: runs the full batch workflow
- `readers.py`: reads TXT and PDF files
- `models.py`: Pydantic model for the structured complaint data
- `llm_processor.py`: calls Gemini and extracts structured data
- `email_generator.py`: generates the customer email draft
- `summary_generator.py`: generates the internal case summary
- `report_writer.py`: writes the consolidated CSV report
- `data/`: input complaint files
- `output/`: contains `structured_data/` (extracted data as JSON files), `customer_emails/`, `case_summaries/` and `final_report.csv`
- `logs/`: contains `app.log`

## Workflow
1. `main.py` finds all TXT and PDF files in the `data` folder.
2. `readers.py` reads the text from each file.
3. `llm_processor.py` sends the text to Gemini and returns structured data, validated with the Pydantic model in `models.py`.
4. `email_generator.py` creates a customer email draft (never sent).
5. `summary_generator.py` creates an internal case summary.
6. `report_writer.py` writes all results to `final_report.csv`.
7. Errors are caught per file, so one bad file does not stop the batch. Events are logged to `logs/app.log`.

## Notes
- All sample complaints are fictional (IDs VS-DEMO-001 to VS-DEMO-005).
- Do not use real customer data with the free Gemini tier.
- The `.env` file holds your API key and is excluded from Git. Never commit it.

## Sample Inputs and Outputs
- Sample inputs: `data/` (5 fictional complaints, 3 TXT and 2 PDF files)
- Sample outputs: `output/structured_data/`, `output/customer_emails/`, `output/case_summaries/` and `output/final_report.csv`
- Demonstration run: `demo_run_output.txt` (includes an empty-file test that failed without stopping the batch)
- Log file: `logs/app.log`

## Rate Limit Note
The free Gemini tier limits requests per minute, so `main.py` waits 15 seconds between files.