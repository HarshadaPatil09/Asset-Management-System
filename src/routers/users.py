from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from src.database.database import get_db
from src.schemas.user import CreateUser, UserResponse, UpdateUser
from src.models.user import User
from src.auth.dependencies import get_current_user
from src.auth.decorator import require_role_permission


router = APIRouter(tags=["Users"])

SUPER_ADMIN_UUID = "11111111-1111-1111-1111-111111111111"
WORKSPACE_OWNER_UUID = "22222222-2222-2222-2222-222222222222"
IT_ADMIN_UUID = "33333333-3333-3333-3333-333333333333"
EMPLOYEE_UUID = "44444444-4444-4444-4444-444444444444"


@router.post("/create-user", response_model=UserResponse, dependencies=[Depends(require_role_permission("/users/create"))])
def create_user(user: CreateUser, db: Session = Depends(get_db), current_user = Depends(get_current_user)):
    if user.role_id == WORKSPACE_OWNER_UUID and current_user.role_id != SUPER_ADMIN_UUID:
        raise HTTPException(status_code=403, detail="Only Super Admin can create Workspace Owner")
    
    if user.role_id in [IT_ADMIN_UUID, EMPLOYEE_UUID] and current_user.role_id != WORKSPACE_OWNER_UUID:
        raise HTTPException(status_code=403, detail="Only Workspace Owner can create IT Admin or Employee")

    new_user = User(
        username=user.username,
        email=user.email,
        role_id=user.role_id,
        workspace_id=user.workspace_id,
        created_by=current_user.id
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
 
    creator = db.query(User).filter(User.id == new_user.created_by).first()
    
    response = UserResponse.from_orm(new_user)
    response.created_by = creator.username if creator else None
    return response

def require_admin_or_owner(current_user):
    if current_user.role_id not in [SUPER_ADMIN_UUID, WORKSPACE_OWNER_UUID]:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access denied. Allowed roles: ['Superadmin', 'Workspace Owner']"
        )

@router.get("/get-all-users", response_model=List[UserResponse])
def get_all_users(db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    require_admin_or_owner(current_user)
    return db.query(User).all()

@router.get("/get-user-by-id", response_model=UserResponse)
def get_user_by_id(user_id: str, db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    require_admin_or_owner(current_user)
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

@router.put("/update-user", response_model=UserResponse)
def update_user(user_id: str, user_data: UpdateUser, db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    require_admin_or_owner(current_user)
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    for key, value in user_data.model_dump(exclude_unset=True).items():
        setattr(user, key, value)

    db.commit()
    db.refresh(user)
    return user

@router.delete("/delete-user")
def soft_delete_user(user_id: str, db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    require_admin_or_owner(current_user)
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    user.status = "Inactive"
    db.commit()
    return {"message": f"User {user.username} has been deactivated successfully."}
