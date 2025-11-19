from pydantic import BaseModel
from typing import Optional, List

class GenerationRequest(BaseModel):
    prompt: str
    negative_prompt: Optional[str] = None
    width: int
    height: int
    num_images: int = 1
    seed: Optional[int] = None

class GenerationResponse(BaseModel):
    job_id: str
    status: str
    images: List[str] = []  # URLs or paths to the generated images

class GenerationStatusResponse(BaseModel):
    job_id: str
    status: str
    images: Optional[List[str]] = None
    error: Optional[str] = None