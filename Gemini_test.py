print("Starting Gemini test...")
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client()

response = client.models.generate_content(
         model="gemini-3.5-flash-lite",
    contents="Reply with one short sentence: Hello from VSolutions.",
)

print(response.text)