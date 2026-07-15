from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.staff import StaffCreate, StaffResponse
from app.crud.staff import create_staff_in_db, get_all_staff_from_db

router = APIRouter(prefix="/staff", tags=["Staff"])

@router.post("/", response_model=StaffResponse, status_code=status.HTTP_201_CREATED)
def create_staff(staff: StaffCreate, db: Session = Depends(get_db)):
    return create_staff_in_db(db=db, staff_in=staff)

@router.get("/", response_model=list[StaffResponse])
def read_staff(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return get_all_staff_from_db(db=db, skip=skip, limit=limit)