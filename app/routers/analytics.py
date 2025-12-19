from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func

from app.database import SessionLocal
from app import models

router = APIRouter(
    prefix="/analytics",
    tags=["Analytics"]
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/summary")
def analytics_summary(db: Session = Depends(get_db)):
    return {
        "total_patients": db.query(models.Patient).count(),
        "total_doctors": db.query(models.Doctor).count(),
        "total_appointments": db.query(models.Appointment).count(),
        "total_care_notes": db.query(models.CareNote).count()
    }
