import json
import requests
import logging
from app.config.settings import settings
from typing import Dict, Any

logger = logging.getLogger(__name__)

class FraudDetectionAgent:
    def __init__(self):
        self.ollama_url = f"{settings.OLLAMA_HOST}/api/generate"
        self.model = settings.LLM_MODEL

    def analyze_transaction(self, transaction_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Use LLM to analyze a financial transaction for fraud.
        """
        prompt = f"""
        Analyze the following financial transaction for potential fraud.
        Transaction Details:
        {json.dumps(transaction_data, indent=2)}
        
        Respond with a JSON object containing two keys:
        - "is_fraudulent": boolean
        - "reasoning": string explanation of why it is or isn't fraudulent.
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
            return json.loads(data.get("response", "{}"))
        except Exception as e:
            logger.error(f"Error calling Ollama API for fraud detection: {e}")
            return {"is_fraudulent": False, "reasoning": "Error analyzing transaction."}

    def analyze_url(self, url: str) -> Dict[str, Any]:
        """
        Use LLM to analyze a URL for phishing characteristics.
        """
        prompt = f"""
        Analyze the following URL for potential phishing indicators (e.g., typosquatting, unusual TLDs, missing HTTPS, impersonation).
        URL: {url}
        
        Respond with a JSON object containing two keys:
        - "is_phishing": boolean
        - "reasoning": string explanation of why it is or isn't phishing.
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
            return json.loads(data.get("response", "{}"))
        except Exception as e:
            logger.error(f"Error calling Ollama API for phishing detection: {e}")
            return {"is_phishing": False, "reasoning": "Error analyzing URL."}

fraud_agent = FraudDetectionAgent()
