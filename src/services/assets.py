from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from datetime import datetime
import re

from src.models.assets import Asset, AllocationStatus, MaintenanceStatus
from src.models.user import User
from src.schemas.assets import CreateAsset, UpdateAsset

def validate_asset_code(asset_code: str):
    if not re.match(r"^[A-Za-z]\d{4}$", asset_code):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid asset code format. Must be one letter followed by 4 digits (e.g., L0001)."
        )

def check_user_permission(current_user: User, allowed_roles: list[str]):
    if current_user.role.name.lower() not in [role.lower() for role in allowed_roles]:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=f"Access denied. Allowed roles: {allowed_roles}"
        )

def create_asset(db: Session, asset_data: CreateAsset, current_user: User):
    # print(asset_data)
    check_user_permission(current_user, ["super_admin", "workspace_owner", "it_admin"])
    validate_asset_code(asset_data.asset_code)

    existing_asset = db.query(Asset).filter(Asset.asset_code == asset_data.asset_code).first()
    if existing_asset:
        raise HTTPException(status_code=400, detail="Asset code already exists.")
    print(asset_data.allocation_status)
    new_asset = Asset(
    **asset_data.model_dump(exclude={"workspace_id"}),
    workspace_id=str(asset_data.workspace_id),
    created_by=current_user.email,
    created_at=datetime.utcnow()
)


    db.add(new_asset)
    db.commit()
    db.refresh(new_asset)
    return new_asset

def get_all_assets(db: Session, current_user: User):
    check_user_permission(current_user, ["super_admin", "workspace_owner", "it_admin"])
    if current_user.role.name.lower() == "super_admin":
        return db.query(Asset).all()
    return db.query(Asset).filter(Asset.workspace_id == current_user.workspace_id).all()

def get_asset_by_id(db: Session, asset_id: str, current_user: User):
    asset = db.query(Asset).filter(Asset.id == asset_id).first()
    if not asset:
        raise HTTPException(status_code=404, detail="Asset not found")
    if current_user.role.name.lower() != "super_admin" and asset.workspace_id != current_user.workspace_id:
        raise HTTPException(status_code=403, detail="Not authorized to access this asset")
    return asset

def update_asset(db: Session, asset_id: str, asset_data: UpdateAsset, current_user: User):
    check_user_permission(current_user, ["super_admin", "workspace_owner", "it_admin"])
    asset = db.query(Asset).filter(Asset.id == asset_id).first()
    if not asset:
        raise HTTPException(status_code=404, detail="Asset not found")
    if current_user.role.name.lower() != "super_admin" and asset.workspace_id != current_user.workspace_id:
        raise HTTPException(status_code=403, detail="Not authorized to update this asset")

    for key, value in asset_data.model_dump(exclude_unset=True).items():
        if key in ["allocation_status", "maintenance_status"] and value is not None:
            value = value.value  
        setattr(asset, key, value)


    asset.updated_at = datetime.utcnow()
    asset.updated_by = current_user.email
    db.commit()
    db.refresh(asset)
    return asset

# ---------------- DELETE ASSET ----------------
def delete_asset(db: Session, asset_id: str, current_user: User):
    check_user_permission(current_user, ["super_admin", "workspace_owner"])
    asset = db.query(Asset).filter(Asset.id == asset_id).first()
    if not asset:
        raise HTTPException(status_code=404, detail="Asset not found")
    if current_user.role.name.lower() != "super_admin" and asset.workspace_id != current_user.workspace_id:
        raise HTTPException(status_code=403, detail="Not authorized to delete this asset")

    db.delete(asset)
    db.commit()
    return {"message": f"Asset '{asset.asset_name}' deleted successfully"}
