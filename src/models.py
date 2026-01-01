"""
Pydantic models for API responses
"""

from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime

class DocumentResponse(BaseModel):
    """Response model for document data"""
    id: int
    document_id: str
    filename: str
    file_path: Optional[str] = None
    file_size: int
    file_type: str
    content: Optional[str] = None
    status: str
    uploaded_at: datetime
    processing_started_at: Optional[datetime] = None
    processing_completed_at: Optional[datetime] = None
    
    class Config:
        from_attributes = True