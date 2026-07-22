from minio import Minio
from app.config.settings import settings
import logging

logger = logging.getLogger(__name__)

def get_minio_client() -> Minio:
    try:
        client = Minio(
            settings.MINIO_ENDPOINT,
            access_key=settings.MINIO_ACCESS_KEY,
            secret_key=settings.MINIO_SECRET_KEY,
            secure=settings.MINIO_SECURE
        )
        
        # Ensure evidence bucket exists
        found = client.bucket_exists(settings.EVIDENCE_BUCKET)
        if not found:
            client.make_bucket(settings.EVIDENCE_BUCKET)
            logger.info(f"Created MinIO bucket '{settings.EVIDENCE_BUCKET}'")
        
        return client
    except Exception as e:
        logger.error(f"Error initializing MinIO client: {e}")
        raise

minio_client = get_minio_client()
