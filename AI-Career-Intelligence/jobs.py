from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session
from models import JobResponse
from database_models import Job as JobModel
from database.session import get_db


router = APIRouter()

def get_api_message():
    return "AI Career Intelligence API"
@router.get("/message")
def read_message(message: str = Depends(get_api_message)):
    return {"message": message}



@router.get("/jobs", response_model=list[JobResponse])
def get_jobs(location: str | None=None, role: str | None=None, db: Session = Depends(get_db)):
    stmt = select(JobModel)

    if location:
        stmt = stmt.where(JobModel.location.ilike(f"%{location}%"))
    if role:
        stmt = stmt.where(JobModel.title.ilike(f"%{role}%"))
    result = db.execute(stmt)
    jobs = result.scalars().all()

    return jobs

