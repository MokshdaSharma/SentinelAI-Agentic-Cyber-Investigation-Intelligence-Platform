from app.repositories.base_repository import BaseRepository
from app.models.investigation import Investigation

class InvestigationRepository(BaseRepository[Investigation]):
    def __init__(self):
        super().__init__(Investigation)

investigation_repository = InvestigationRepository()
