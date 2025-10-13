from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from src.database.database import get_db
from src.schemas.workspace import CreateWorkspace, UpdateWorkspace
from src.services.workspaceowner import (
    create_workspace,
    get_all_workspaces,
    update_workspace,
    delete_workspace
)
from src.auth.dependencies import get_current_user
from src.models.user import User

router = APIRouter(tags=["Workspace"])

@router.post("/create-workspace")
def create(workspace_data: CreateWorkspace, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return create_workspace(db=db, workspace_data=workspace_data, current_user=current_user)

@router.get("/read-workspace-detail")
def read_all(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return get_all_workspaces(db=db, current_user=current_user)

@router.put("/update-workspace")
def update(workspace_id: str, data: UpdateWorkspace, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return update_workspace(db=db, workspace_id=workspace_id, data=data, current_user=current_user)

@router.delete("/delete-workspace")
def delete(workspace_id: str, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return delete_workspace(db=db, workspace_id=workspace_id, current_user=current_user)
