from sqlalchemy.orm import Session
from app.models.staff import StaffModel
from app.schemas.staff import StaffCreate

def create_staff_in_db(db: Session, staff_in: StaffCreate) -> StaffModel:
    db_staff = StaffModel(**staff_in.model_dump())
    db.add(db_staff)
    db.commit()
    db.refresh(db_staff)
    return db_staff

def get_all_staff_from_db(db: Session, skip: int = 0, limit: int = 100) -> list[StaffModel]:
    return db.query(StaffModel).offset(skip).limit(limit).all()