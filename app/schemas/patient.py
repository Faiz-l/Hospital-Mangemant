from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional

class PatientBase(BaseModel):
    name: str = Field(..., max_length=255)
    age: int = Field(..., ge=0, le=150)
    gender: str = Field(..., max_length=50)
    disease: str = Field(..., max_length=255)
    doctor_id: int

class PatientCreate(PatientBase):
    pass

class PatientResponse(PatientBase):
    id: int
    admission_date: datetime

    class Config:
        from_attributes = True