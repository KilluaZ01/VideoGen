from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from src.database import get_db
from src.models.workflow import Workflow
from src.schemas.workflow import WorkflowCreate, WorkflowResponse
from src.services.workflow_service import WorkflowService

router = APIRouter()
workflow_service = WorkflowService()

@router.post("/", response_model=WorkflowResponse)
def create_workflow(workflow: WorkflowCreate, db: Session = Depends(get_db)):
    try:
        return workflow_service.create_workflow(db=db, workflow=workflow)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/{workflow_id}", response_model=WorkflowResponse)
def get_workflow(workflow_id: int, db: Session = Depends(get_db)):
    workflow = workflow_service.get_workflow(db=db, workflow_id=workflow_id)
    if not workflow:
        raise HTTPException(status_code=404, detail="Workflow not found")
    return workflow

@router.get("/", response_model=list[WorkflowResponse])
def list_workflows(db: Session = Depends(get_db)):
    return workflow_service.list_workflows(db=db)

@router.delete("/{workflow_id}", response_model=dict)
def delete_workflow(workflow_id: int, db: Session = Depends(get_db)):
    try:
        workflow_service.delete_workflow(db=db, workflow_id=workflow_id)
        return {"detail": "Workflow deleted successfully"}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))