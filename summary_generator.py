from models import ComplaintData
from llm_processor import generate_text

SUMMARY_PROMPT = """You are a customer support analyst at VSolutions.
Write a concise internal case summary for management, using only the case details provided.
Use exactly these five headings, each followed by one or two sentences:
Case Overview:
Key Issue:
Action Taken:
Current Status:
Recommended Next Action:
Rules:
- Do not invent facts, names, dates, or actions.
- If a detail is missing or null, write "Not provided".
- Recommended Next Action may be a sensible suggestion based on the status, and must be clearly an internal recommendation.
- Keep the whole summary under 120 words.
"""


def generate_case_summary(data: ComplaintData) -> str:
    return generate_text(SUMMARY_PROMPT, data.model_dump_json(indent=2))


if __name__ == "__main__":
    from pathlib import Path

    json_text = Path("output/structured_data/complaint_001.json").read_text(encoding="utf-8")
    sample = ComplaintData.model_validate_json(json_text)
    print(generate_case_summary(sample))