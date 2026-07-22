from fastapi import APIRouter, Depends, status, UploadFile, File, Form, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
import uuid
import os
from app.database.session import get_db
from app.schemas.evidence import EvidenceCreate, EvidenceResponse, EvidenceUpdate
from app.services.evidence_service import evidence_service
from app.models.user import User
from app.dependencies.auth import get_current_user
from app.database.minio_client import minio_client
from app.config.settings import settings
from io import BytesIO

router = APIRouter()

@router.post("/", response_model=EvidenceResponse, status_code=status.HTTP_201_CREATED)
async def upload_evidence(
    complaint_id: uuid.UUID = Form(...),
    file: UploadFile = File(...),
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Upload evidence to MinIO and save metadata.
    """
    file_bytes = await file.read()
    file_size = len(file_bytes)
    object_name = f"{complaint_id}/{uuid.uuid4()}_{file.filename}"
    
    try:
        minio_client.put_object(
            settings.EVIDENCE_BUCKET,
            object_name,
            data=BytesIO(file_bytes),
            length=file_size,
            content_type=file.content_type
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to upload to object storage: {str(e)}")

    evidence_in = EvidenceCreate(
        complaint_id=complaint_id,
        file_name=file.filename,
        file_type=file.content_type,
        file_size=str(file_size),
        s3_url=f"{settings.EVIDENCE_BUCKET}/{object_name}"
    )

    return await evidence_service.upload_evidence_metadata(db, evidence_in, current_user)

@router.get("/{evidence_id}", response_model=EvidenceResponse)
async def get_evidence(
    evidence_id: uuid.UUID,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Get evidence metadata by ID.
    """
    return await evidence_service.get_evidence(db, evidence_id)
