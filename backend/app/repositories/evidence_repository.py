from app.repositories.base_repository import BaseRepository
from app.models.evidence import Evidence

class EvidenceRepository(BaseRepository[Evidence]):
    def __init__(self):
        super().__init__(Evidence)

evidence_repository = EvidenceRepository()
