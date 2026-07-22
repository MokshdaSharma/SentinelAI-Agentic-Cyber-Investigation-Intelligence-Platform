from app.repositories.base_repository import BaseRepository
from app.models.audit import AuditLog

class AuditRepository(BaseRepository[AuditLog]):
    def __init__(self):
        super().__init__(AuditLog)

audit_repository = AuditRepository()
