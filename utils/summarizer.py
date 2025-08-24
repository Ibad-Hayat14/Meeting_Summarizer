import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def summarize_text(transcript: str) -> str:
    resp = client.chat.completions.create(
        model="llama3-8b-8192",
        messages=[
            {"role": "system", "content": "You are a meeting summarizer. Extract key points, decisions, and action items."},
            {"role": "user", "content": f"Here is the meeting transcript:\n\n{transcript}"}
        ],
        temperature=0.3
    )
    # Groq SDK returns a dict-like message; access like below:
    return resp.choices[0].message.content
