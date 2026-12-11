# Architecture Diagram

```mermaid
flowchart TD
    A[data folder: TXT/PDF complaints] --> B[main.py: batch loop]
    B --> C[readers.py: extract text]
    C --> D[llm_processor.py: Gemini + Pydantic]
    D --> E[structured_data JSON]
    D --> F[email_generator.py]
    D --> G[summary_generator.py]
    F --> H[customer_emails]
    G --> I[case_summaries]
    E --> J[report_writer.py]
    J --> K[final_report.csv]
    B -.-> L[logs/app.log]
```