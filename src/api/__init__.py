# src/api/__init__.py

from fastapi import APIRouter

router = APIRouter()

from .v1 import generations, jobs, workflows

router.include_router(generations.router, prefix="/generations", tags=["generations"])
router.include_router(jobs.router, prefix="/jobs", tags=["jobs"])
router.include_router(workflows.router, prefix="/workflows", tags=["workflows"])