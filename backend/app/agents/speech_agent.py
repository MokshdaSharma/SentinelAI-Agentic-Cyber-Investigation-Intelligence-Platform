import logging
import requests
import json
from app.config.settings import settings

logger = logging.getLogger(__name__)

class SpeechAgent:
    def __init__(self):
        self.ollama_url = f"{settings.OLLAMA_HOST}/api/generate"
        self.model = settings.LLM_MODEL
        # In a full implementation, we would load the Whisper model here
        # import whisper
        # self.whisper_model = whisper.load_model("base")

    def transcribe_audio(self, audio_bytes: bytes) -> dict:
        """
        Transcribe audio bytes using Speech-to-Text.
        In this hackathon MVP, we simulate audio transcription and use the LLM
        for extracting intent or threat keywords (simulating Mozilla Common Voice / LibriSpeech pipelines).
        """
        logger.info("Transcribing audio via Speech Agent...")
        
        # Simulate extracted raw text (in a real app, this would be from whisper.transcribe())
        simulated_transcript = "Hello, your bank account has been compromised. Please share your OTP immediately to block unauthorized transactions."
        
        # Use LLM for Named Entity Recognition/Intent Extraction from the transcript
        prompt = f"""
        Extract the primary intent and any suspicious keywords from the following audio transcript.
        Transcript: {simulated_transcript}
        
        Respond with a JSON object containing keys "intent" and "suspicious_keywords" (a list of strings).
        """
        
        payload = {
            "model": self.model,
            "prompt": prompt,
            "stream": False,
            "format": "json"
        }
        
        try:
            response = requests.post(self.ollama_url, json=payload)
            response.raise_for_status()
            data = response.json()
            llm_result = json.loads(data.get("response", "{}"))
        except Exception as e:
            logger.error(f"Error calling Ollama API for Speech Understanding: {e}")
            llm_result = {}
            
        return {
            "transcript": simulated_transcript,
            "confidence": 0.98,
            "analysis": llm_result
        }

speech_agent = SpeechAgent()
