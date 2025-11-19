from sqlalchemy import Column, Integer, String, DateTime, func
from database import Base

class Job(Base):
    __tablename__ = 'jobs'

    id = Column(Integer, primary_key=True, index=True)
    script_text = Column(String, nullable=False)
    chunk_length_minutes = Column(Integer, nullable=False)
    clip_duration_seconds = Column(Integer, nullable=False)
    total_chunks = Column(Integer, nullable=False)
    completed_chunks = Column(Integer, default=0)
    status = Column(String, nullable=False, default='pending')
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())