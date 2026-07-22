from app.core.celery_app import celery_app
from app.ai.orchestrator import ai_orchestrator
import logging

logger = logging.getLogger(__name__)

@celery_app.task
def process_evidence_task(evidence_id: str, file_bytes: bytes, file_type: str):
    """
    Background task to run heavy AI processing on uploaded evidence.
    """
    logger.info(f"Processing evidence {evidence_id}")
    try:
        result = ai_orchestrator.process_evidence(file_bytes, file_type)
        # We would normally update the DB here with the result
        return result
    except Exception as e:
        logger.error(f"Failed to process evidence: {e}")
        raise
