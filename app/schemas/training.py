from pydantic import BaseModel, EmailStr, Field
from typing import Optional, List
from datetime import date

class TrainingBookingRequest(BaseModel):
    company_name: str = Field(..., min_length=2, max_length=100, description="Company name")
    contact_person: str = Field(..., min_length=2, max_length=100, description="Contact person name")
    email: EmailStr = Field(..., description="Contact email")
    phone: str = Field(..., min_length=10, max_length=15, description="Contact phone")
    training_type: str = Field(..., description="Type of training required")
    participants_count: int = Field(..., gt=0, le=500, description="Number of participants")
    preferred_dates: List[date] = Field(..., min_items=1, max_items=3, description="Preferred training dates")
    industry_type: Optional[str] = Field(None, max_length=50, description="Industry type")
    current_certifications: Optional[str] = Field(None, max_length=200, description="Current food safety certifications")
    requirements: Optional[str] = Field(None, max_length=1000, description="Specific training requirements")
    budget_range: Optional[str] = Field(None, max_length=50, description="Budget range")
