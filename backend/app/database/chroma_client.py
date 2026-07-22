import chromadb
from app.config.settings import settings
import logging

logger = logging.getLogger(__name__)

def get_chroma_client() -> chromadb.HttpClient:
    try:
        client = chromadb.HttpClient(
            host=settings.CHROMA_HOST,
            port=settings.CHROMA_PORT
        )
        # Verify connection
        client.heartbeat()
        logger.info("Successfully connected to ChromaDB")
        return client
    except Exception as e:
        logger.error(f"Error initializing ChromaDB client: {e}")
        raise

chroma_client = get_chroma_client()
