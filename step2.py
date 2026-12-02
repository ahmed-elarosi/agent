import os

from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise ValueError("API_KEY is not set")

client = genai.Client()

history: list[types.Content] = []

while True:
    user_input = input("You: ").strip()

    if not user_input:
        continue
    if user_input.lower() in ("exit", "quit"):
        break

    history.append(
        types.Content(
            role="user",
            parts=[types.Part.from_text(text=user_input)],
        )
    )

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=history,
    )
    reply_text = response.text or ""
    print("Assistant:", reply_text)

    history.append(
        types.Content(
            role="model",
            parts=[types.Part.from_text(text=response.text)],
        )
    )
