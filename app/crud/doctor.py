from sqlalchemy.orm import Session
from app.models.doctor import DoctorModel
from app.schemas.doctor import DoctorCreate, DoctorUpdate

def create_doctor_in_db(db: Session, doctor_in: DoctorCreate) -> DoctorModel:
    db_doctor = DoctorModel(**doctor_in.model_dump())
    db.add(db_doctor)
    db.commit()
    db.refresh(db_doctor)
    return db_doctor

def get_all_doctors_from_db(db: Session, skip: int = 0, limit: int = 100) -> list[DoctorModel]:
    return db.query(DoctorModel).offset(skip).limit(limit).all()

def get_doctor_by_id_from_db(db: Session, doctor_id: int) -> DoctorModel | None:
    return db.query(DoctorModel).filter(DoctorModel.id == doctor_id).first()

def update_doctor_in_db(db: Session, db_doctor: DoctorModel, doctor_update: DoctorUpdate) -> DoctorModel:
    update_data = doctor_update.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_doctor, field, value)
    db.commit()
    db.refresh(db_doctor)
    return db_doctor

def delete_doctor_from_db(db: Session, doctor_id: int) -> bool:
    db_doctor = db.query(DoctorModel).filter(DoctorModel.id == doctor_id).first()
    if db_doctor:
        db.delete(db_doctor)
        db.commit()
        return True
    return False