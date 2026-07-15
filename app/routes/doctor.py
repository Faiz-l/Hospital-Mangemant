from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.doctor import DoctorCreate, DoctorResponse, DoctorUpdate
from app.crud.doctor import (
    create_doctor_in_db,
    get_all_doctors_from_db,
    get_doctor_by_id_from_db,
    update_doctor_in_db,
    delete_doctor_from_db
)

router = APIRouter(prefix="/doctor", tags=["Doctors"])

@router.post("/", response_model=DoctorResponse, status_code=status.HTTP_201_CREATED)
def create_doctor(doctor: DoctorCreate, db: Session = Depends(get_db)):
    return create_doctor_in_db(db=db, doctor_in=doctor)

@router.get("/", response_model=list[DoctorResponse])
def read_doctors(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return get_all_doctors_from_db(db=db, skip=skip, limit=limit)

@router.get("/{doctor_id}", response_model=DoctorResponse)
def read_doctor(doctor_id: int, db: Session = Depends(get_db)):
    db_doctor = get_doctor_by_id_from_db(db=db, doctor_id=doctor_id)
    if not db_doctor:
        raise HTTPException(status_code=404, detail=f"Doctor with ID {doctor_id} not found")
    return db_doctor

@router.put("/{doctor_id}", response_model=DoctorResponse)
def update_doctor(doctor_id: int, doctor_update: DoctorUpdate, db: Session = Depends(get_db)):
    db_doctor = get_doctor_by_id_from_db(db=db, doctor_id=doctor_id)
    if not db_doctor:
        raise HTTPException(status_code=404, detail=f"Doctor with ID {doctor_id} not found")
    return update_doctor_in_db(db=db, db_doctor=db_doctor, doctor_update=doctor_update)

@router.delete("/{doctor_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_doctor(doctor_id: int, db: Session = Depends(get_db)):
    success = delete_doctor_from_db(db=db, doctor_id=doctor_id)
    if not success:
        raise HTTPException(status_code=404, detail=f"Doctor with ID {doctor_id} not found")
    return None