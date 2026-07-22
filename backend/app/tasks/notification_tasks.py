from app.core.celery_app import celery_app
import logging

logger = logging.getLogger(__name__)

@celery_app.task
def send_email_notification(email: str, subject: str, body: str):
    """
    Background task to send email notifications.
    """
    logger.info(f"Sending email to {email} with subject '{subject}'")
    # Integration with SMTP or notification service would go here
    return True
