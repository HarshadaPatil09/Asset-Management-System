from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from src.database.database import get_db
from src.schemas.user import CreateUser
from src.services.auth import (
    register_user,
    login_user,
    forgot_password_,
    reset_password_,
    change_password_,
    logout_
)
from src.auth.dependencies import get_current_user
from src.models.user import User

router = APIRouter(tags=["Auth"])  

@router.post("/register")
def register(
    user: CreateUser,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return register_user(user_data=user, current_user=current_user, db=db)

@router.post("/login")
def login(username: str, password: str, db: Session = Depends(get_db)):
    return login_user(username, password, db)

@router.post("/forget-password")
def forget_password(email: str, db: Session = Depends(get_db)):
    return forgot_password_(db=db, email=email)

@router.post("/reset-password")
def reset_password(token: str, new_password: str, db: Session = Depends(get_db)):
    return reset_password_(db=db, token=token, new_password=new_password)

@router.post("/change-password")
def change_password(
    old_password: str,
    new_password: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return change_password_(db=db, current_user=current_user, old_password=old_password, new_password=new_password)

@router.post("/logout")
def logout(
    session_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return logout_(db=db, session_id=session_id, current_user=current_user)
