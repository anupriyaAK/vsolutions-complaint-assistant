from models import ComplaintData
from llm_processor import generate_text

EMAIL_PROMPT = """You are a customer support executive at VSolutions.
Write a professional reply email to the customer, using only the case details provided.

Rules:
- Start with "Subject:" on the first line, then a blank line, then the email body.
- Greet the customer by name. If no name is given, use "Dear Customer".
- Open with a short, sincere apology or acknowledgement of the inconvenience.
- Briefly summarize the issue using only the words in issue_description. Do not add requests, demands, or actions the customer did not state.
- State the resolution or current case status honestly. For "Open", say the case has been registered. For "Escalated", say it has been escalated. Do not say the case is being reviewed, investigated, or assigned unless case_status or resolution_provided says so.
- Do not promise refunds, dates, visits, or actions that are not in the case details.
- Do not invent names, order numbers, or facts.
- Keep it polite, warm, clear, and under 150 words.
- Sign off as "VSolutions Customer Support".
"""

def generate_customer_email(data: ComplaintData) -> str:
    return generate_text(EMAIL_PROMPT, data.model_dump_json(indent=2))


if __name__ == "__main__":
    from pathlib import Path

    json_text = Path("output/structured_data/complaint_001.json").read_text(encoding="utf-8")
    sample = ComplaintData.model_validate_json(json_text)
    print(generate_customer_email(sample))