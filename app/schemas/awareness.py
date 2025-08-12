from pydantic import BaseModel, EmailStr, Field
from typing import Optional

class AwarenessBookingRequest(BaseModel):
    name: str = Field(..., min_length=2, max_length=100, description="Participant name")
    email: EmailStr = Field(..., description="Participant email")
    phone: str = Field(..., min_length=10, max_length=15, description="Participant phone")
    preferred_date: str = Field(..., description="Preferred session date")
    session_type: str = Field(..., description="Type of awareness session")
    organization: Optional[str] = Field(None, max_length=100, description="Organization name")
    participants_count: Optional[int] = Field(1, gt=0, le=100, description="Number of participants")
    message: Optional[str] = Field(None, max_length=500, description="Additional message")
