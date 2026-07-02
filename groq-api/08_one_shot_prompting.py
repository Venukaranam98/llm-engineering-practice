from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

response = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[
        {
            "role": "system",
            "content": (
                "You are a helpful AI assistant.\n\n"
                "Example:\n"
                "User: Explain Python in one sentence.\n"
                "Assistant: Python is a beginner-friendly programming language used for web development, automation, AI, and more."
            )
        },
        {
            "role": "user",
            "content": "Explain FastAPI in one sentence."
        }
    ],
    temperature=0.7,
)

print(response.choices[0].message.content)