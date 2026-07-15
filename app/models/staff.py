from sqlalchemy import Column, Integer, String, Float
from app.database import Base

class StaffModel(Base):
    __tablename__ = "staff"

    id = Column(Integer, primary_key=True, autoincrement=True, index=True)
    name = Column(String(255), nullable=False)
    role = Column(String(100), nullable=False)  # e.g., Nurse, Receptionist
    shift = Column(String(50), nullable=False)  # e.g., Morning, Night
    salary = Column(Float, default=0.0, nullable=False)