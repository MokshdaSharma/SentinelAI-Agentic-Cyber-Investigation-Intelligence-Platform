import os
import requests
import chromadb
from app.config.settings import settings
import logging
from typing import List, Dict, Any
from pathlib import Path

logger = logging.getLogger(__name__)

# Initialize ChromaDB connection (assuming local for now)
DB_DIR = Path(__file__).parent.parent.parent.parent / "data" / "chromadb"
if not DB_DIR.exists():
    # Fallback to local dir if running from different path
    DB_DIR = Path("data/chromadb")
    
chroma_client = chromadb.PersistentClient(path=str(DB_DIR))

try:
    collection = chroma_client.get_collection(name="legal_knowledge")
except Exception as e:
    logger.warning(f"legal_knowledge collection not found. RAG functionality may be limited. {e}")
    collection = None

class RAGAgent:
    def __init__(self):
        self.ollama_url = f"{settings.OLLAMA_HOST}/api/generate"
        self.model = settings.LLM_MODEL

    def retrieve_context(self, query: str, n_results: int = 3) -> str:
        """
        Retrieve relevant context from ChromaDB.
        """
        if not collection:
            return "No knowledge base available."
            
        try:
            results = collection.query(
                query_texts=[query],
                n_results=n_results
            )
            
            if not results['documents'] or not results['documents'][0]:
                return "No relevant context found."
                
            return "\n\n".join(results['documents'][0])
        except Exception as e:
            logger.error(f"Error retrieving context from ChromaDB: {e}")
            return "Error retrieving context."

    def generate_summary(self, query: str, provided_context: str = "") -> str:
        """
        Generate summary using local Ollama model, enriched with RAG.
        """
        retrieved_context = self.retrieve_context(query)
        context = f"{provided_context}\n\nAdditional Legal Context:\n{retrieved_context}"
        
        full_prompt = f"Context: {context}\n\nTask: {query}\n\nPlease answer based on the context provided."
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
            return "AI Generation Failed. Please ensure Ollama is running."

    def generate_embeddings(self, text: str) -> List[float]:
        """
        Generate embeddings via Ollama (fallback for non-Chroma workflows).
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
