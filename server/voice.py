import os
import whisper
import httpx
from anthropic import AsyncAnthropic

# Initialize Whisper model locally
# Using base model for ~1 second local transcription on a Pi
try:
    print("Loading Whisper model...")
    model = whisper.load_model("base")
    print("Whisper model loaded.")
except Exception as e:
    print(f"Failed to load Whisper: {e}")
    model = None

# Initialize Anthropic Claude API client
anthropic_api_key = os.getenv("ANTHROPIC_API_KEY", "")
client = AsyncAnthropic(api_key=anthropic_api_key) if anthropic_api_key else None

def transcribe_audio(audio_file_path: str) -> str:
    """
    Transcribes audio using local Whisper model.
    """
    if not model:
        return "Whisper model not initialized."
    try:
        result = model.transcribe(audio_file_path)
        return result["text"].strip()
    except Exception as e:
        return f"Transcription error: {e}"

async def query_llm(prompt: str, context: list) -> str:
    """
    Queries Claude Haiku API (or fallback to Ollama if configured).
    """
    if not client:
        return "Anthropic API key not configured. Set ANTHROPIC_API_KEY."

    system_prompt = "You are Home OS, a smart assistant managing a house. Keep answers very brief, friendly, and helpful."
    
    messages = []
    for msg in context:
        if msg['role'] in ['user', 'assistant']:
            messages.append({"role": msg['role'], "content": msg['content']})
    messages.append({"role": "user", "content": prompt})

    try:
        response = await client.messages.create(
            max_tokens=150,
            messages=messages,
            model="claude-3-haiku-20240307",
            system=system_prompt,
        )
        return response.content[0].text
    except Exception as e:
        return f"Error connecting to LLM: {e}"

# Optional: Ollama integration stub
async def query_ollama(prompt: str, context: list) -> str:
    """
    Example stub for querying local Ollama (llama3)
    """
    try:
        async with httpx.AsyncClient() as http_client:
            response = await http_client.post(
                "http://localhost:11434/api/generate",
                json={
                    "model": "llama3",
                    "prompt": prompt,
                    "stream": False
                }
            )
            data = response.json()
            return data.get("response", "")
    except Exception as e:
        return f"Ollama error: {e}"
