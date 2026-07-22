import logging
import requests
import json
from app.config.settings import settings

logger = logging.getLogger(__name__)

class OCRAgent:
    def __init__(self):
        self.ollama_url = f"{settings.OLLAMA_HOST}/api/generate"
        self.model = settings.LLM_MODEL

    def extract_text(self, image_bytes: bytes) -> dict:
        """
        Extract text from image bytes using OCR.
        In this hackathon MVP, we simulate OCR extraction and use the LLM
        for Document Understanding (simulating FUNSD/CORD datasets).
        """
        logger.info("Extracting text via OCR Agent...")
        
        # Simulate extracted raw text (in a real app, this would be pytesseract/easyocr)
        simulated_raw_text = "INVOICE #10293\nDate: 2023-10-15\nAmount: $5,000.00\nTo: John Doe\nAcct: 9988776655"
        
        # Use LLM for Document Understanding (Named Entity Recognition from OCR)
        prompt = f"""
        Extract key entities from the following OCR text.
        Text: {simulated_raw_text}
        
        Respond with a JSON object containing a key "entities" which is a list of objects with "type" and "value".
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
            entities = llm_result.get("entities", [])
        except Exception as e:
            logger.error(f"Error calling Ollama API for Document Understanding: {e}")
            entities = []
            
        return {
            "text": simulated_raw_text,
            "confidence": 0.95,
            "entities": entities
        }

ocr_agent = OCRAgent()
