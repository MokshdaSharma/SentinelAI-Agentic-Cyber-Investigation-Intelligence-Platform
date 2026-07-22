from pydantic import BaseModel
from typing import Optional, Any
import uuid
from datetime import datetime

class ComplaintBase(BaseModel):
    title: str
    description: str
    category: str

class ComplaintCreate(ComplaintBase):
    pass

class ComplaintUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    category: Optional[str] = None
    status: Optional[str] = None
    assigned_officer_id: Optional[uuid.UUID] = None
    extracted_entities: Optional[Any] = None

class ComplaintResponse(ComplaintBase):
    id: uuid.UUID
    status: str
    citizen_id: uuid.UUID
    assigned_officer_id: Optional[uuid.UUID] = None
    extracted_entities: Optional[Any] = None
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True
