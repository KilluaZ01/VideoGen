from sqlalchemy.orm import Session
from sqlalchemy import update
from src.models.job import Job
from src.models.generation import Generation
from src.services.comfyui_client import ComfyUIClient
from src.utils.error_handler import handle_error

class JobProcessor:
    def __init__(self, db: Session, comfyui_client: ComfyUIClient):
        self.db = db
        self.comfyui_client = comfyui_client

    def process_job(self, job_id: int):
        job = self.db.query(Job).filter(Job.id == job_id).first()
        if not job:
            handle_error(f"Job with id {job_id} not found.")
            return

        try:
            # Update job status to 'processing'
            job.status = 'processing'
            self.db.commit()

            # Generate image using ComfyUI
            image_url = self.comfyui_client.generate_image(job.script_text)

            # Create a new generation record
            generation = Generation(job_id=job.id, image_url=image_url)
            self.db.add(generation)
            self.db.commit()

            # Update job status to 'completed'
            job.status = 'completed'
            self.db.commit()

        except Exception as e:
            job.status = 'failed'
            self.db.commit()
            handle_error(f"Error processing job {job_id}: {str(e)}")