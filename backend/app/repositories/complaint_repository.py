from app.repositories.base_repository import BaseRepository
from app.models.complaint import Complaint

class ComplaintRepository(BaseRepository[Complaint]):
    def __init__(self):
        super().__init__(Complaint)

complaint_repository = ComplaintRepository()
