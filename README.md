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
```mermaid
flowchart TD
    A[data/ folder: .txt, .pdf] --> B[readers.py: text extraction]
    B --> C[llm_processor.py: structured extraction<br/>Gemini + Pydantic]
    C --> D[email_generator.py: customer email]
    C --> E[summary_generator.py: case summary]
    D --> F[report_writer.py]
    E --> F
    C --> F
    F --> G[output/structured_data]
    F --> H[output/customer_emails]
    F --> I[output/case_summaries]
    F --> J[output/final_report.csv]
```
A text version is also available in [architecture.md](architecture.md).

Workflow per file: read file, extract structured data, generate customer email,
generate internal summary, save outputs. Files are processed one after another;
a failure in one file is logged and the batch continues.

## Technology Stack
- Python 3.x
- Google Gemini API
- Pydantic (structured output validation)
- pypdf (PDF reading)
- python-dotenv (environment variables)
- Python `logging`
- Git and GitHub

## Extracted Fields (Pydantic schema)
Customer name, email, phone number, complaint category, issue description,
resolution provided, complaint (Yes/No), escalation required (Yes/No),
supporting document available (Yes/No), overall case status.

## Project Structure