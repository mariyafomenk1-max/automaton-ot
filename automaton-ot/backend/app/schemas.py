from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime

class RequestCreate(BaseModel):
    fullname: str
    organization: str
    phone: Optional[str] = None
    email: Optional[EmailStr] = None
    course: str
    comment: Optional[str] = None

class RequestOut(RequestCreate):
    id: int
    created_at: datetime
    pdf_path: Optional[str]
    processed: bool

    class Config:
        orm_mode = True
