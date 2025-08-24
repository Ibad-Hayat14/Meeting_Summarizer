import os
from groq import Groq   
from dotenv import load_dotenv


load_dotenv() 

# Initialize Groq client
client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

def transcribe_audio(audio_path):
    with open(audio_path, "rb") as file:
        transcription = client.audio.transcriptions.create(
            file=file,
            model="whisper-large-v3",
            response_format="verbose_json",
            language="en",
            temperature=0.0
        )
    return transcription.text

