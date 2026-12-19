# VSolutions Customer Complaint Processing Assistant

An AI-powered batch workflow that turns customer complaint documents into
structured data, customer response emails and internal case summaries.

## Problem Statement
VSolutions receives customer complaints as text and PDF documents. Reading each
one and writing replies and internal notes by hand is slow and inconsistent.
This project automates that work.

## Solution Overview
The application reads every complaint file in the `data/` folder and uses the
Google Gemini API to process each one. For each complaint it produces:
- Structured data (validated JSON)
- A customer response email (generated and saved, never sent)
- An internal case summary

It also writes one consolidated CSV report for the whole batch.

## Architecture

![Architecture Diagram](docs/architecture.png)

1. `main.py` scans the `data/` folder and processes each TXT and PDF file in a loop.
2. `readers.py` extracts the text from the file.
3. `llm_processor.py` sends the text to Gemini and validates the response with a Pydantic model, producing the structured data (JSON).
4. The extracted data is used by `email_generator.py` to create the customer response email, and by `summary_generator.py` to create the internal case summary.
5. `report_writer.py` saves the outputs and builds the consolidated `final_report.csv`.
6. Events and errors are written to `logs/app.log`. If one file fails, the error is logged and the batch continues with the next file.

The Mermaid source is also available in [architecture.md](architecture.md).

## Approach
- **Workflow:** each complaint file is processed in separate steps for extraction, email and summary. The application does not use one large LLM call.
- **Prompt engineering:** each AI task has its own prompt, and the email prompt tells the model not to invent information.
- **Structured output:** the Gemini response is validated with a Pydantic model, and the raw response is not saved.
- **Error handling:** each file is handled separately, so one failed file does not stop the batch.
- **Rate limits:** files are processed one after another, with a 15-second wait between files to respect the free Gemini rate limit.
- **Emails:** generated emails are saved to files and are never sent.
- **Logging:** key events and errors are written to `logs/app.log`.

## Source Code
| File | Purpose |
|---|---|
| `main.py` | Runs the batch workflow |
| `readers.py` | Reads TXT and PDF files |
| `models.py` | Pydantic models |
| `llm_processor.py` | Gemini structured extraction |
| `email_generator.py` | Customer email generation |
| `summary_generator.py` | Internal case summary generation |
| `report_writer.py` | Saves JSON, emails, summaries and the CSV report |


## Setup
1. Clone the repository:
   - `git clone https://github.com/anupriyaAK/vsolutions-complaint-assistant.git`
   - `cd vsolutions-complaint-assistant`
2. Create and activate a virtual environment (Windows PowerShell):
   - `python -m venv .venv`
   - `.venv\Scripts\Activate.ps1`
3. Install dependencies:
   - `pip install -r requirements.txt`
4. Copy `.env.example` to `.env` and add your own Gemini API key:
   - `GEMINI_API_KEY=your_api_key_here`

## How to Run
Put the complaint files (`.txt` or `.pdf`) in the `data/` folder, then run:

`python main.py`

Results are saved in the `output/` folder, and events are logged to `logs/app.log`. 
