from sqlalchemy import text,select
from session import SessionLocal
from database_models import Job

db = SessionLocal()
try:
    stmt = select(Job).order_by(Job.id)
    result = db.execute(stmt)
    jobs = result.scalars().all()
    for job in jobs:
        print(job.id,job.title,job.company,job.location)

    # new_job = Job(
    #     title="SQLAlchemy Test Job",
    #     company="Test Company",
    #     location="Pune"
    # )
    # db.add(new_job)
    # db.commit()
    # db.refresh(new_job)
    # print("New Job ID:", new_job.id)
    # print("Job Title:", new_job.title)
    # print("Company:", new_job.company)
    # print("Location:", new_job.location)

    job = db.get(Job,9)
    if job is not None:
        print("Job found:",job.title)
        job.title = "Updated SQLAlchemy test job"
        db.commit()
        db.refresh(job)
        print("Updated job title: ", job.title)
    else:
        print("Job not found")

    job = db.get(Job,9)
    if job is not None:
        print("Job found", job.title)
        db.delete(job)
        db.commit()
        
    else:
        print("Job not found")

    deleted_job = db.get(Job,9)
    if deleted_job is None:
        print("Verified: Job deleted from database")
    else:
        print("Job still exists")

finally:
    db.close()

