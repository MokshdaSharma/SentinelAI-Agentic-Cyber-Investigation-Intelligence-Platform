from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List
import uuid
from app.database.session import get_db
from app.schemas.investigation import InvestigationCreate, InvestigationResponse, InvestigationUpdate
from app.services.investigation_service import investigation_service
from app.models.user import User
from app.dependencies.auth import get_current_user

router = APIRouter()

@router.post("/", response_model=InvestigationResponse, status_code=status.HTTP_201_CREATED)
async def create_investigation(
    investigation_in: InvestigationCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Create a new investigation (Officer role).
    """
    return await investigation_service.create_investigation(db, investigation_in, current_user)

@router.get("/", response_model=List[InvestigationResponse])
async def list_investigations(
    skip: int = 0,
    limit: int = 100,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    List investigations.
    """
    return await investigation_service.list_investigations(db, skip=skip, limit=limit)

@router.get("/{investigation_id}", response_model=InvestigationResponse)
async def get_investigation(
    investigation_id: uuid.UUID,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Get investigation by ID.
    """
    return await investigation_service.get_investigation(db, investigation_id)

@router.put("/{investigation_id}", response_model=InvestigationResponse)
async def update_investigation(
    investigation_id: uuid.UUID,
    investigation_in: InvestigationUpdate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Update investigation details.
    """
    return await investigation_service.update_investigation(db, investigation_id, investigation_in)
