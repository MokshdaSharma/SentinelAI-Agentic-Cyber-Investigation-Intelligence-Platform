from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import HTTPException, status
from app.schemas.investigation import InvestigationCreate, InvestigationUpdate
from app.models.investigation import Investigation
from app.repositories.investigation_repository import investigation_repository
from app.repositories.complaint_repository import complaint_repository
from app.models.user import User
import uuid

class InvestigationService:
    async def create_investigation(self, db: AsyncSession, investigation_in: InvestigationCreate, current_user: User) -> Investigation:
        complaint = await complaint_repository.get(db, id=investigation_in.complaint_id)
        if not complaint:
            raise HTTPException(status_code=404, detail="Complaint not found")
            
        investigation_dict = investigation_in.model_dump()
        investigation_dict["lead_officer_id"] = current_user.id
        investigation_dict["status"] = "Open"
        
        # Update complaint status
        complaint.status = "Under Investigation"
        complaint.assigned_officer_id = current_user.id
        await complaint_repository.update(db, db_obj=complaint, obj_in={
            "status": "Under Investigation",
            "assigned_officer_id": current_user.id
        })
        
        return await investigation_repository.create(db, obj_in=investigation_dict)

    async def get_investigation(self, db: AsyncSession, investigation_id: uuid.UUID) -> Investigation:
        investigation = await investigation_repository.get(db, id=investigation_id)
        if not investigation or investigation.is_deleted:
            raise HTTPException(status_code=404, detail="Investigation not found")
        return investigation

    async def update_investigation(self, db: AsyncSession, investigation_id: uuid.UUID, investigation_in: InvestigationUpdate) -> Investigation:
        investigation = await self.get_investigation(db, investigation_id)
        update_data = investigation_in.model_dump(exclude_unset=True)
        return await investigation_repository.update(db, db_obj=investigation, obj_in=update_data)

    async def list_investigations(self, db: AsyncSession, skip: int = 0, limit: int = 100):
        return await investigation_repository.get_all(db, skip=skip, limit=limit)

investigation_service = InvestigationService()
