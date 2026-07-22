from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import HTTPException, status
from app.schemas.evidence import EvidenceCreate, EvidenceUpdate
from app.models.evidence import Evidence
from app.repositories.evidence_repository import evidence_repository
from app.models.user import User
import uuid

class EvidenceService:
    async def upload_evidence_metadata(self, db: AsyncSession, evidence_in: EvidenceCreate, current_user: User) -> Evidence:
        evidence_dict = evidence_in.model_dump()
        evidence_dict["uploaded_by"] = current_user.id
        return await evidence_repository.create(db, obj_in=evidence_dict)

    async def get_evidence(self, db: AsyncSession, evidence_id: uuid.UUID) -> Evidence:
        evidence = await evidence_repository.get(db, id=evidence_id)
        if not evidence or evidence.is_deleted:
            raise HTTPException(status_code=404, detail="Evidence not found")
        return evidence

    async def update_evidence(self, db: AsyncSession, evidence_id: uuid.UUID, evidence_in: EvidenceUpdate) -> Evidence:
        evidence = await self.get_evidence(db, evidence_id)
        update_data = evidence_in.model_dump(exclude_unset=True)
        return await evidence_repository.update(db, db_obj=evidence, obj_in=update_data)

evidence_service = EvidenceService()
