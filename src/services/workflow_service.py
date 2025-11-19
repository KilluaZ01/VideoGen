from sqlalchemy.orm import Session
from typing import List
from src.models.workflow import Workflow
from src.models.job import Job
from src.schemas.workflow import WorkflowCreate, WorkflowUpdate
from src.utils.error_handler import handle_error

class WorkflowService:
    def __init__(self, db: Session):
        self.db = db

    def create_workflow(self, workflow_data: WorkflowCreate) -> Workflow:
        try:
            workflow = Workflow(**workflow_data.dict())
            self.db.add(workflow)
            self.db.commit()
            self.db.refresh(workflow)
            return workflow
        except Exception as e:
            handle_error(e)

    def get_workflow(self, workflow_id: int) -> Workflow:
        try:
            return self.db.query(Workflow).filter(Workflow.id == workflow_id).first()
        except Exception as e:
            handle_error(e)

    def update_workflow(self, workflow_id: int, workflow_data: WorkflowUpdate) -> Workflow:
        try:
            workflow = self.get_workflow(workflow_id)
            if workflow:
                for key, value in workflow_data.dict(exclude_unset=True).items():
                    setattr(workflow, key, value)
                self.db.commit()
                self.db.refresh(workflow)
                return workflow
            return None
        except Exception as e:
            handle_error(e)

    def delete_workflow(self, workflow_id: int) -> bool:
        try:
            workflow = self.get_workflow(workflow_id)
            if workflow:
                self.db.delete(workflow)
                self.db.commit()
                return True
            return False
        except Exception as e:
            handle_error(e)

    def list_workflows(self) -> List[Workflow]:
        try:
            return self.db.query(Workflow).all()
        except Exception as e:
            handle_error(e)