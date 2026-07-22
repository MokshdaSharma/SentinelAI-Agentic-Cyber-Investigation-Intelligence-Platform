from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import HTTPException, status
from app.schemas.complaint import ComplaintCreate, ComplaintUpdate
from app.models.complaint import Complaint
from app.repositories.complaint_repository import complaint_repository
from app.models.user import User
import uuid

class ComplaintService:
    async def create_complaint(self, db: AsyncSession, complaint_in: ComplaintCreate, current_user: User) -> Complaint:
        complaint_dict = complaint_in.model_dump()
        complaint_dict["citizen_id"] = current_user.id
        return await complaint_repository.create(db, obj_in=complaint_dict)

    async def get_complaint(self, db: AsyncSession, complaint_id: uuid.UUID) -> Complaint:
        complaint = await complaint_repository.get(db, id=complaint_id)
        if not complaint or complaint.is_deleted:
            raise HTTPException(status_code=404, detail="Complaint not found")
        return complaint

    async def update_complaint(self, db: AsyncSession, complaint_id: uuid.UUID, complaint_in: ComplaintUpdate) -> Complaint:
        complaint = await self.get_complaint(db, complaint_id)
        update_data = complaint_in.model_dump(exclude_unset=True)
        return await complaint_repository.update(db, db_obj=complaint, obj_in=update_data)

    async def list_complaints(self, db: AsyncSession, skip: int = 0, limit: int = 100):
        return await complaint_repository.get_all(db, skip=skip, limit=limit)

complaint_service = ComplaintService()
