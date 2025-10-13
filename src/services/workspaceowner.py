from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from src.models.workspace import Workspace
from src.schemas.workspace import CreateWorkspace, UpdateWorkspace
from src.models.user import User

def create_workspace(db: Session, workspace_data: CreateWorkspace, current_user: User):
    if current_user.role.name not in ["super_admin", "workspace_owner"]:
        raise HTTPException(status_code=403, detail="Not authorized")

    new_workspace = Workspace(
        **workspace_data.dict(),
        created_by=current_user.username,
        owner_id=current_user.id
    )

    db.add(new_workspace)
    db.commit()
    db.refresh(new_workspace)
    return {"message": "Workspace created successfully", "workspace_id": new_workspace.id}


def get_all_workspaces(db: Session, current_user: User):
    if current_user.role.name not in ["super_admin", "workspace_owner"]:
        raise HTTPException(status_code=403, detail="Not authorized")

    workspaces = db.query(Workspace).all()
    return workspaces


def update_workspace(db: Session, workspace_id: str, data: UpdateWorkspace, current_user: User):
    workspace = db.query(Workspace).filter(Workspace.id == workspace_id).first()
    if not workspace:
        raise HTTPException(status_code=404, detail="Workspace not found")

    if current_user.role.name not in ["super_admin", "workspace_owner"]:
        raise HTTPException(status_code=403, detail="Not authorized")

    for key, value in data.dict(exclude_unset=True).items():
        setattr(workspace, key, value)

    db.commit()
    db.refresh(workspace)
    return {"message": "Workspace updated successfully"}


def delete_workspace(db: Session, workspace_id: str, current_user: User):
    workspace = db.query(Workspace).filter(Workspace.id == workspace_id).first()
    if not workspace:
        raise HTTPException(status_code=404, detail="Workspace not found")

    if current_user.role.name not in ["super_admin", "workspace_owner"]:
        raise HTTPException(status_code=403, detail="Not authorized")

    db.delete(workspace)
    db.commit()
    return {"message": "Workspace deleted successfully"}
