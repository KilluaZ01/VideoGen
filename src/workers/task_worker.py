from sqlalchemy.orm import Session
from src.models.job import Job
from src.models.generation import Generation
from src.services.comfyui_client import ComfyUIClient
from src.utils.retry_logic import retry_task
import logging

logger = logging.getLogger(__name__)

class TaskWorker:
    def __init__(self, db: Session, comfyui_client: ComfyUIClient):
        self.db = db
        self.comfyui_client = comfyui_client

    def process_task(self, job_id: int):
        job = self.db.query(Job).filter(Job.id == job_id).first()
        if not job:
            logger.error(f"Job with id {job_id} not found.")
            return

        try:
            logger.info(f"Processing job {job_id}: {job.script_text}")
            image = self.comfyui_client.generate_image(job.script_text)
            self.save_generation(job_id, image)
            self.update_job_status(job_id, "completed")
        except Exception as e:
            logger.error(f"Error processing job {job_id}: {str(e)}")
            self.update_job_status(job_id, "failed")
            retry_task(self.process_task, job_id)

    def save_generation(self, job_id: int, image: bytes):
        generation = Generation(job_id=job_id, image=image)
        self.db.add(generation)
        self.db.commit()
        logger.info(f"Saved generation for job {job_id}.")

    def update_job_status(self, job_id: int, status: str):
        job = self.db.query(Job).filter(Job.id == job_id).first()
        if job:
            job.status = status
            self.db.commit()
            logger.info(f"Updated job {job_id} status to {status}.")