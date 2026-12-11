import os
import time
from dotenv import load_dotenv
from google import genai
from google.genai import types
from models import ComplaintData


load_dotenv()

MODEL_NAME = "gemini-3.5-flash-lite"

SYSTEM_PROMPT = """You are a customer support analyst at VSolutions.
Read the document and extract the details into the required fields.
Rules:
- Use only information in the document. Never invent details.
- If a detail is missing, leave it empty (null).
- is_complaint is false if the document is not a customer complaint.
- escalation_required is true only if the document shows the case needs a senior team.
- supporting_document_available is true only if the document mentions an attached or available proof.
- case_status must be one of: Open, Pending, Under Review, Escalated, Resolved.
"""

def extract_complaint_data(text: str, max_attempts: int = 4) -> ComplaintData:
    client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

    for attempt in range(1, max_attempts + 1):
        try:
            response = client.models.generate_content(
                model=MODEL_NAME,
                contents=f"Complaint document:\n\n{text}",
                config=types.GenerateContentConfig(
                    system_instruction=SYSTEM_PROMPT,
                    response_mime_type="application/json",
                    response_schema=ComplaintData,
                    temperature=0,
                ),
            )
            return response.parsed
        except Exception as error:
            temporary = "503" in str(error) or "429" in str(error)
            if not temporary or attempt == max_attempts:
                raise
            wait_seconds = 5 * attempt
            print(f"Temporary error. Retrying in {wait_seconds}s (attempt {attempt}/{max_attempts})...")
            time.sleep(wait_seconds)
    return response.parsed

def generate_text(system_prompt: str, user_content: str, max_attempts: int = 4) -> str:
    client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

    for attempt in range(1, max_attempts + 1):
        try:
            response = client.models.generate_content(
                model=MODEL_NAME,
                contents=user_content,
                config=types.GenerateContentConfig(
                    system_instruction=system_prompt,
                    temperature=0.3,
                ),
            )
            return response.text
        except Exception as error:
            temporary = "503" in str(error) or "429" in str(error)
            if not temporary or attempt == max_attempts:
                raise
            wait_seconds = 5 * attempt
            print(f"Temporary error. Retrying in {wait_seconds}s (attempt {attempt}/{max_attempts})...")
            time.sleep(wait_seconds)
if __name__ == "__main__":
    sample = (
        "Hello, I am Test Customer (test@example.com). "
        "My order VS-DEMO-999 arrived damaged. Please send a replacement."
    )
    result = extract_complaint_data(sample)
    print(result.model_dump_json(indent=2))