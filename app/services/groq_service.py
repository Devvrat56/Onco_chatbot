# app/services/groq_service.py

from groq import Groq
import os
from config import Config

# Main chat client
client = Groq(api_key=Config.GROQ_API_KEY)

# Whisper client - use Groq's OpenAI-compatible endpoint
whisper_client = Groq(
    api_key=Config.GROQ_API_KEY,
    base_url="https://api.groq.com/openai/v1"   # This is correct for v0.9.0
)

def ask_groq(messages: list, temperature=0.45, max_tokens=320):
    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=messages,
            temperature=temperature,
            max_tokens=max_tokens,
            top_p=0.9
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        raise Exception(f"Groq API error: {str(e)}")


def transcribe_audio(audio_bytes: bytes, language: str = "en"):
    try:
        # Save temporarily
        temp_path = "temp_audio.webm"
        with open(temp_path, "wb") as f:
            f.write(audio_bytes)

        with open(temp_path, "rb") as audio_file:
            transcription = whisper_client.audio.transcriptions.create(
                file=("audio.webm", audio_file),
                model="whisper-large-v3",
                language=language,
                response_format="text"
            )

        return transcription.text.strip() if hasattr(transcription, 'text') else str(transcription).strip()

    except Exception as e:
        raise Exception(f"Transcription failed: {str(e)}")
    finally:
        if os.path.exists(temp_path):
            os.unlink(temp_path)