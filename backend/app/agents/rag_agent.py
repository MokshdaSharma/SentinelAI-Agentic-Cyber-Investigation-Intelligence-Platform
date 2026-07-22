import requests
from app.config.settings import settings
import logging
from typing import List

logger = logging.getLogger(__name__)

class RAGAgent:
    def __init__(self):
        self.ollama_url = f"{settings.OLLAMA_HOST}/api/generate"
        self.model = settings.LLM_MODEL

    def generate_summary(self, context: str, prompt: str) -> str:
        """
        Generate summary using local Ollama model.
        """
        full_prompt = f"Context: {context}\n\nTask: {prompt}"
        payload = {
            "model": self.model,
            "prompt": full_prompt,
            "stream": False
        }
        
        try:
            response = requests.post(self.ollama_url, json=payload)
            response.raise_for_status()
            data = response.json()
            return data.get("response", "")
        except Exception as e:
            logger.error(f"Error calling Ollama API: {e}")
            return "AI Generation Failed."

    def generate_embeddings(self, text: str) -> List[float]:
        """
        Generate embeddings via Ollama.
        """
        embed_url = f"{settings.OLLAMA_HOST}/api/embeddings"
        payload = {
            "model": self.model,
            "prompt": text
        }
        try:
            response = requests.post(embed_url, json=payload)
            response.raise_for_status()
            data = response.json()
            return data.get("embedding", [])
        except Exception as e:
            logger.error(f"Error calling Ollama Embeddings API: {e}")
            return []

rag_agent = RAGAgent()
