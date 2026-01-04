from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class StudyItem(BaseModel):
    id: Optional[int] = None
    title: str
    description: Optional[str] = None
    status: str = "pending"  # pending, in_progress, completed
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class StudyItemCreate(BaseModel):
    title: str
    description: Optional[str] = None
    status: str = "pending"


class StudyItemUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    status: Optional[str] = None

