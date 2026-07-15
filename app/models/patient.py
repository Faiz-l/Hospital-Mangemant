from datetime import datetime, timezone
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base

class PatientModel(Base):
    __tablename__ = "patients"

    id = Column(Integer, primary_key=True, autoincrement=True, index=True)
    name = Column(String(255), nullable=False)
    age = Column(Integer, nullable=False)
    gender = Column(String(50), nullable=False)
    disease = Column(String(255), nullable=False)
    
    # Automatic current UTC time save karne ke liye lambda function
    admission_date = Column(DateTime, default=lambda: datetime.now(timezone.utc), nullable=False)
    
    # Foreign Key jo Doctors table ki ID se connect karti hai
    doctor_id = Column(Integer, ForeignKey("doctors.id", ondelete="CASCADE"), nullable=False)

    doctor = relationship("DoctorModel", back_populates="patients")