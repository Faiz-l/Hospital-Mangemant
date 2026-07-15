from sqlalchemy.orm import Session
from app.models.patient import PatientModel
from app.schemas.patient import PatientCreate

def create_patient_in_db(db: Session, patient_in: PatientCreate) -> PatientModel:
    db_patient = PatientModel(**patient_in.model_dump())
    db.add(db_patient)
    db.commit()
    db.refresh(db_patient)
    return db_patient

def get_all_patients_from_db(db: Session, skip: int = 0, limit: int = 100) -> list[PatientModel]:
    return db.query(PatientModel).offset(skip).limit(limit).all()

def get_patients_by_doctor_from_db(db: Session, doctor_id: int) -> list[PatientModel]:
    return db.query(PatientModel).filter(PatientModel.doctor_id == doctor_id).all()

def delete_patient_from_db(db: Session, patient_id: int) -> bool:
    db_patient = db.query(PatientModel).filter(PatientModel.id == patient_id).first()
    if db_patient:
        db.delete(db_patient)
        db.commit()
        return True
    return False