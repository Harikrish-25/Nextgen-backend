from pydantic import BaseModel, EmailStr, Field
from typing import Optional

class ContactRequest(BaseModel):
    name: str = Field(..., min_length=2, max_length=100, description="Sender name")
    email: EmailStr = Field(..., description="Sender email")
    phone: str = Field(..., min_length=10, max_length=15, description="Sender phone")
    subject: str = Field(..., min_length=5, max_length=100, description="Message subject")
    message: str = Field(..., min_length=10, max_length=1000, description="Message content")
    company: Optional[str] = Field(None, max_length=100, description="Company name")
    inquiry_type: Optional[str] = Field(None, max_length=50, description="Type of inquiry")
