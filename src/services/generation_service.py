from sqlalchemy.orm import Session
from fastapi import HTTPException
from src.models.generation import Generation
from src.models.job import Job
from src.schemas.generation import GenerationCreate, GenerationResponse
from src.services.comfyui_client import ComfyUIClient

class GenerationService:
    def __init__(self, db: Session):
        self.db = db
        self.comfyui_client = ComfyUIClient()

    def create_generation(self, generation_data: GenerationCreate) -> GenerationResponse:
        job = Job(**generation_data.job.dict())
        self.db.add(job)
        self.db.commit()
        self.db.refresh(job)

        try:
            image_url = self.comfyui_client.generate_image(generation_data.prompt)
            generation = Generation(job_id=job.id, image_url=image_url)
            self.db.add(generation)
            self.db.commit()
            self.db.refresh(generation)
            return GenerationResponse(**generation.__dict__)
        except Exception as e:
            self.db.rollback()
            raise HTTPException(status_code=500, detail=str(e))

    def get_generation(self, generation_id: int) -> GenerationResponse:
        generation = self.db.query(Generation).filter(Generation.id == generation_id).first()
        if not generation:
            raise HTTPException(status_code=404, detail="Generation not found")
        return GenerationResponse(**generation.__dict__)