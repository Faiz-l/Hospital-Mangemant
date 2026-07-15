from pydantic import BaseModel, Field

class StaffBase(BaseModel):
    name: str = Field(..., max_length=255)
    role: str = Field(..., max_length=100)
    shift: str = Field(..., max_length=50)
    salary: float = Field(default=0.0, ge=0.0)

class StaffCreate(StaffBase):
    pass

class StaffResponse(StaffBase):
    id: int

    class Config:
        from_attributes = True