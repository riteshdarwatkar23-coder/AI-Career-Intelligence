from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy.orm import Session
from jobs import router as jobs_router
from models import Job, JobResponse, DeleteJobResponse
from database_models import Job as JobModel
from database.session import get_db
from sqlalchemy.exc import SQLAlchemyError
                            
app = FastAPI()
app.include_router(jobs_router)


@app.get("/jobs/{job_id}", response_model= JobResponse)
def get_job(job_id: int, db: Session = Depends(get_db)):
    job = db.get(JobModel, job_id)

    if job is None:
        raise HTTPException(
            status_code=404,
            detail="Job not found"
        )

    return job
    

    
@app.post("/jobs",status_code=201, response_model= JobResponse)
def create_job(job: Job, db: Session = Depends(get_db)):
    new_job = JobModel(
        title=job.title,
        company=job.company,
        location=job.location
    )
    try:
        db.add(new_job)
        db.commit()
        db.refresh(new_job)
        
    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(status_code=500, detail="Database operation failed")
    return new_job



@app.put("/jobs/{job_id}", response_model= JobResponse)
def update_job(job_id: int, job: Job, db: Session = Depends(get_db)):
    existing_job = db.get(JobModel, job_id)
    if existing_job is None:
        raise HTTPException(status_code=404, detail="Job not found")
    try:
        existing_job.title = job.title
        existing_job.company = job.company
        existing_job.location = job.location
        db.commit()
        db.refresh(existing_job)
    except SQLAlchemyError:
            db.rollback()
            raise HTTPException(status_code=500, detail="Database operation failed")
    return existing_job


@app.delete("/jobs/{job_id}", response_model= DeleteJobResponse)
def delete_job(job_id: int, db: Session = Depends(get_db)):
    existing_job = db.get(JobModel, job_id)

    if existing_job is None:
        raise HTTPException(
            status_code= 404,
            detail="Job not found"
        )
    try:
        deleted_job = {
            "id": existing_job.id,
            "title": existing_job.title,
            "company": existing_job.company,
            "location": existing_job.location
        }

        db.delete(existing_job)
        db.commit()
    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Database operation failed"
        )
    

    return {
        "message": "Job deleted successfully",
        "job": deleted_job
    }


