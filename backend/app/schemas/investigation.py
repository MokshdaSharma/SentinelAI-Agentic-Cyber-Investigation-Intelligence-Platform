from pydantic import BaseModel
from typing import Optional, Any
import uuid
from datetime import datetime

class InvestigationBase(BaseModel):
    complaint_id: uuid.UUID
    lead_officer_id: uuid.UUID
    status: str = "Open"
    notes: Optional[str] = None
    ai_summary: Optional[str] = None

class InvestigationCreate(BaseModel):
    complaint_id: uuid.UUID

class InvestigationUpdate(BaseModel):
    status: Optional[str] = None
    notes: Optional[str] = None
    ai_summary: Optional[str] = None
    lead_officer_id: Optional[uuid.UUID] = None

class InvestigationResponse(InvestigationBase):
    id: uuid.UUID
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True
