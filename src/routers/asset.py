from fastapi import APIRouter, Depends, Path
from sqlalchemy.orm import Session
from typing import List
from uuid import UUID

from src.database.database import get_db
from src.schemas.assets import CreateAsset, UpdateAsset, AssetResponse
from src.services.assets import (
    create_asset,
    get_all_assets,
    get_asset_by_id,
    update_asset,
    delete_asset
)
from src.auth.dependencies import get_current_user
from src.models.user import User

router = APIRouter(tags=["Assets"])

@router.post("/add-assets", response_model=AssetResponse)
def create_new_asset(
    asset_data: CreateAsset,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return create_asset(db=db, asset_data=asset_data, current_user=current_user)

@router.get("/view-assets", response_model=List[AssetResponse])
def read_all_assets(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return get_all_assets(db=db, current_user=current_user)

@router.get("/get-asset-by-id", response_model=AssetResponse)
def read_asset_by_id(
    asset_id: UUID = Path(...),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return get_asset_by_id(db=db, asset_id=str(asset_id), current_user=current_user)

@router.put("/update-asset-by-id", response_model=AssetResponse)
def update_existing_asset(
    asset_id: UUID = Path(...),
    asset_data: UpdateAsset = ...,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return update_asset(db=db, asset_id=str(asset_id), asset_data=asset_data, current_user=current_user)

@router.delete("/delete-asset-by-id")
def delete_existing_asset(
    asset_id: UUID = Path(...),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return delete_asset(db=db, asset_id=str(asset_id), current_user=current_user)
