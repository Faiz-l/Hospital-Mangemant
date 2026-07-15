from sqlalchemy import Column, Integer, String, Float
from sqlalchemy.orm import relationship
from app.database import Base

class DoctorModel(Base):
    __tablename__ = "doctors"

    id = Column(Integer, primary_key=True, autoincrement=True, index=True)
    name = Column(String(255), nullable=False)
    specialization = Column(String(255), nullable=False)
    email = Column(String(255), unique=True, nullable=False, index=True)
    phone = Column(String(50), nullable=True)
    salary = Column(Float, default=0.0, nullable=False)

    # Doctor delete hone par uske saare patients cascade delete ho jayenge
    patients = relationship(
        "PatientModel", 
        back_populates="doctor", 
        cascade="all, delete-orphan",
        passive_deletes=True
    )