from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class Workflow(Base):
    __tablename__ = 'workflows'

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    description = Column(String, nullable=True)
    created_at = Column(Integer, nullable=False)
    updated_at = Column(Integer, nullable=False)

    jobs = relationship("Job", back_populates="workflow")

class Job(Base):
    __tablename__ = 'jobs'

    id = Column(Integer, primary_key=True, index=True)
    script_text = Column(String, nullable=False)
    chunk_length_minutes = Column(Integer, nullable=False)
    clip_duration_seconds = Column(Integer, nullable=False)
    total_chunks = Column(Integer, nullable=False)
    completed_chunks = Column(Integer, default=0)
    status = Column(String, nullable=False)
    created_at = Column(Integer, nullable=False)
    updated_at = Column(Integer, nullable=False)

    workflow_id = Column(Integer, ForeignKey('workflows.id'))
    workflow = relationship("Workflow", back_populates="jobs")