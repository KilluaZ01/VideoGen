from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class JobCreate(BaseModel):
    script_text: str
    chunk_length_minutes: int
    clip_duration_seconds: int

class JobStatus(BaseModel):
    id: int
    script_text: str
    chunk_length_minutes: int
    clip_duration_seconds: int
    total_chunks: int
    completed_chunks: int
    status: str
    created_at: datetime
    updated_at: datetime

class JobResponse(BaseModel):
    id: int
    status: str
    created_at: datetime
    updated_at: datetime

class JobUpdate(BaseModel):
    completed_chunks: Optional[int] = None
    status: Optional[str] = None