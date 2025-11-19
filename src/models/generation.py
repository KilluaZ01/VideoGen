from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class Generation(Base):
    __tablename__ = 'generations'

    id = Column(Integer, primary_key=True, index=True)
    job_id = Column(Integer, ForeignKey('jobs.id'))
    status = Column(String, index=True)
    image_url = Column(String)
    created_at = Column(Integer)
    updated_at = Column(Integer)

    job = relationship("Job", back_populates="generations")