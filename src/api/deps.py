from sqlalchemy.orm import Session
from fastapi import Depends, HTTPException
from .database import get_db
from .models.job import Job
from .schemas.job import JobCreate

def get_job(job_id: int, db: Session = Depends(get_db)) -> Job:
    job = db.query(Job).filter(Job.id == job_id).first()
    if job is None:
        raise HTTPException(status_code=404, detail="Job not found")
    return job

def create_job(job: JobCreate, db: Session = Depends(get_db)) -> Job:
    db_job = Job(**job.dict())
    db.add(db_job)
    db.commit()
    db.refresh(db_job)
    return db_job