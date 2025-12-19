# Healthcare Management System

A backend healthcare platform built using FastAPI and MySQL to manage patients, doctors, appointments, and care notes.

## Features
- Patient onboarding
- Doctor management
- Appointment scheduling
- Clinical care notes
- Analytics dashboard APIs

## Tech Stack
- Backend: FastAPI (Python)
- Database: MySQL
- ORM: SQLAlchemy
- API Docs: Swagger (OpenAPI)

## Architecture
Client → FastAPI Routers → Service Logic → SQLAlchemy ORM → MySQL

## How to Run
1. Create virtual environment
2. Install dependencies
3. Run `uvicorn app.main:app --reload`
4. Access `/docs`

## Future Improvements
- Authentication & authorization
- Role-based access (doctor, admin)
- Frontend dashboard
- Cloud deployment
