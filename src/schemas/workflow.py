from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

class JobBase(BaseModel):
    script_text: str
    chunk_length_minutes: int
    clip_duration_seconds: int

class JobCreate(JobBase):
    pass

class Job(JobBase):
    id: int
    total_chunks: int
    completed_chunks: int
    status: str
    created_at: datetime
    updated_at: datetime

    class Config:
        orm_mode = True

class WorkflowBase(BaseModel):
    name: str
    description: Optional[str] = None

class WorkflowCreate(WorkflowBase):
    job_ids: List[int]

class Workflow(WorkflowBase):
    id: int
    created_at: datetime
    updated_at: datetime
    jobs: List[Job] = []

    class Config:
        orm_mode = True