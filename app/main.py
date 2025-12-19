from fastapi import FastAPI
from app.database import engine
from app import models
from app.routers import patients
from app.routers import doctors
from app.routers import care_notes
from app.routers import analytics



app = FastAPI(title="Healthcare Care Management Platform")

models.Base.metadata.create_all(bind=engine)

app.include_router(patients.router)
app.include_router(doctors.router)
app.include_router(care_notes.router)
app.include_router(analytics.router)




@app.get("/")
def root():
    return {"status": "Healthcare API running"}
