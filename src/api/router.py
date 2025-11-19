from fastapi import APIRouter
from .v1 import generations, jobs, workflows

router = APIRouter()

router.include_router(generations.router, prefix="/generations", tags=["generations"])
router.include_router(jobs.router, prefix="/jobs", tags=["jobs"])
router.include_router(workflows.router, prefix="/workflows", tags=["workflows"])