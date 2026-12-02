import os

from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise ValueError("API_KEY is not set")

client = genai.Client()

response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=["Explain what an AI Agent is in one sentence."],
)

print(response.text)
