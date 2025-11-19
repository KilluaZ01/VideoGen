from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from src.database import get_db
from src.schemas.job import JobCreate, JobStatus
from src.services.generation_service import create_job, get_job_status

router = APIRouter()

@router.post("/jobs/", response_model=JobStatus)
async def create_new_job(job: JobCreate, db: Session = Depends(get_db)):
    try:
        return await create_job(job, db)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/jobs/{job_id}", response_model=JobStatus)
async def read_job_status(job_id: int, db: Session = Depends(get_db)):
    job_status = await get_job_status(job_id, db)
    if job_status is None:
        raise HTTPException(status_code=404, detail="Job not found")
    return job_status