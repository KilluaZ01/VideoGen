from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from src.schemas.generation import GenerationCreate, GenerationResponse
from src.services.generation_service import GenerationService
from src.database import get_db

router = APIRouter()

@router.post("/", response_model=GenerationResponse)
async def create_generation(generation: GenerationCreate, db: Session = Depends(get_db)):
    try:
        generation_service = GenerationService(db)
        result = await generation_service.create_generation(generation)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/{generation_id}", response_model=GenerationResponse)
async def get_generation(generation_id: int, db: Session = Depends(get_db)):
    try:
        generation_service = GenerationService(db)
        result = await generation_service.get_generation(generation_id)
        if not result:
            raise HTTPException(status_code=404, detail="Generation not found")
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))