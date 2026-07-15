from pydantic import BaseModel, EmailStr, Field
from typing import Optional, List

class DoctorBase(BaseModel):
    name: str = Field(..., max_length=255)
    specialization: str = Field(..., max_length=255)
    email: EmailStr
    phone: Optional[str] = Field(None, max_length=50)
    salary: float = Field(default=0.0, ge=0.0)

class DoctorCreate(DoctorBase):
    pass

class DoctorUpdate(BaseModel):
    name: Optional[str] = Field(None, max_length=255)
    specialization: Optional[str] = Field(None, max_length=255)
    email: Optional[EmailStr] = None
    phone: Optional[str] = Field(None, max_length=50)
    salary: Optional[float] = Field(None, ge=0.0)

class DoctorResponse(DoctorBase):
    id: int

    class Config:
        from_attributes = True