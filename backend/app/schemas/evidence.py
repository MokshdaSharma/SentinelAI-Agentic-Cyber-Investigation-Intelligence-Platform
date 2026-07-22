from pydantic import BaseModel
from typing import Optional, Any
import uuid
from datetime import datetime

class EvidenceBase(BaseModel):
    complaint_id: uuid.UUID
    file_name: str
    file_type: str
    file_size: str
    s3_url: str

class EvidenceCreate(EvidenceBase):
    pass

class EvidenceUpdate(BaseModel):
    hash_value: Optional[str] = None
    ocr_result: Optional[Any] = None

class EvidenceResponse(EvidenceBase):
    id: uuid.UUID
    hash_value: Optional[str] = None
    ocr_result: Optional[Any] = None
    uploaded_by: uuid.UUID
    created_at: datetime
    
    class Config:
        from_attributes = True
