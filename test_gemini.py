
from google import genai
import os

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("API Key not found!")
else:
    client = genai.Client(api_key=api_key)

    response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents="You are an AI QA Agent. Introduce yourself in two simple sentences."
)

    print("\nAI RESPONSE:")
    print(response.text)
