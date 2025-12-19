from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from pydantic import BaseModel

from app.database import SessionLocal
from app import models

router = APIRouter(
    prefix="/care-notes",
    tags=["Care Notes"]
)

# ---------------- DB Dependency ----------------
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# ---------------- Schemas ----------------
class CareNoteCreate(BaseModel):
    patient_id: int
    doctor_id: int
    note_text: str

class CareNoteResponse(CareNoteCreate):
    id: int

    class Config:
        from_attributes = True

# ---------------- Routes ----------------
@router.post("/", response_model=CareNoteResponse)
def create_care_note(data: CareNoteCreate, db: Session = Depends(get_db)):
    patient = db.query(models.Patient).filter(models.Patient.id == data.patient_id).first()
    doctor = db.query(models.Doctor).filter(models.Doctor.id == data.doctor_id).first()

    if not patient:
        raise HTTPException(status_code=404, detail="Patient not found")
    if not doctor:
        raise HTTPException(status_code=404, detail="Doctor not found")

    note = models.CareNote(**data.dict())
    db.add(note)
    db.commit()
    db.refresh(note)
    return note

@router.get("/", response_model=List[CareNoteResponse])
def get_care_notes(db: Session = Depends(get_db)):
    return db.query(models.CareNote).all()
