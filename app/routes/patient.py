from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.patient import PatientCreate, PatientResponse
from app.crud.doctor import get_doctor_by_id_from_db
from app.crud.patient import (
    create_patient_in_db,
    get_all_patients_from_db,
    get_patients_by_doctor_from_db,
    delete_patient_from_db
)

router = APIRouter(prefix="/patient", tags=["Patients"])

@router.post("/", response_model=PatientResponse, status_code=status.HTTP_201_CREATED)
def admit_patient(patient: PatientCreate, db: Session = Depends(get_db)):
    # Structural Check: Ensure the target doctor exists before writing to DB
    assigned_doctor = get_doctor_by_id_from_db(db=db, doctor_id=patient.doctor_id)
    if not assigned_doctor:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Cannot admit patient. Assigned doctor_id {patient.doctor_id} does not exist."
        )
    return create_patient_in_db(db=db, patient_in=patient)

@router.get("/", response_model=list[PatientResponse])
def read_patients(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return get_all_patients_from_db(db=db, skip=skip, limit=limit)

@router.get("/by-doctor/{doctor_id}", response_model=list[PatientResponse])
def read_patients_by_doctor(doctor_id: int, db: Session = Depends(get_db)):
    assigned_doctor = get_doctor_by_id_from_db(db=db, doctor_id=doctor_id)
    if not assigned_doctor:
        raise HTTPException(status_code=404, detail=f"Doctor with ID {doctor_id} not found")
    return get_patients_by_doctor_from_db(db=db, doctor_id=doctor_id)

@router.delete("/{patient_id}", status_code=status.HTTP_204_NO_CONTENT)
def discharge_patient(patient_id: int, db: Session = Depends(get_db)):
    success = delete_patient_from_db(db=db, patient_id=patient_id)
    if not success:
        raise HTTPException(status_code=404, detail=f"Patient with ID {patient_id} not found")
    return None