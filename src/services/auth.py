from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from src.models.user import User
from src.models.role import Role
from src.schemas.user import CreateUser
from src.auth.jwt_handler import create_access_token, create_refresh_token
from passlib.context import CryptContext
from src.config.settings import settings
from datetime import datetime, timedelta
import hashlib
from jose import jwt, JWTError
import uuid
from src.models.session import SessionModel  

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def hash_password(password: str):
    return pwd_context.hash(password)

def verify_password(plain, hashed):
    return pwd_context.verify(plain, hashed)

def sha256_hash(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()

def deactivate_all_sessions(db: Session, user_id: str):
    db.query(SessionModel).filter(
        SessionModel.user_id == user_id, SessionModel.status == "active"
    ).update({"status": "inactive"})
    db.commit()

def register_user(user_data: CreateUser, current_user, db: Session):


    creator = current_user

    if creator.role.name == "super_admin" and user_data.role_name != "workspace_owner":
        raise HTTPException(status_code=403, detail="Super Admin can only create workspace owners")

    if creator.role.name == "workspace_owner" and user_data.role_name not in ["it_admin", "employee"]:
        raise HTTPException(status_code=403, detail="Workspace owner can only create IT admin or employees")

    role = db.query(Role).filter(Role.name == user_data.role_name).first()
    if not role:
        raise HTTPException(status_code=404, detail="Role not found")

    new_user = User(
        username=user_data.username,
        email=user_data.email,
        password=hash_password(user_data.password),
        role_id=role.id,
        created_by=creator.username,
        city=user_data.city,
        state=user_data.state,
        country=user_data.country,
        pincode=user_data.pincode,
        department=user_data.department,
        designation=user_data.designation,
        phone=user_data.phone,
        address=user_data.address,
        date_of_joining=user_data.date_of_joining,
        gender=user_data.gender,
        age=user_data.age
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return {"message": "User registered successfully", "user_id": new_user.id}

def login_user(username: str, password: str, db: Session):
    user = db.query(User).filter(User.username == username).first()
    if not user or not pwd_context.verify(password, user.password):
        raise HTTPException(status_code=401, detail="Invalid credentials")

    payload = {"sub": user.id, "role": user.role.name}
    access_token = create_access_token(payload, settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    refresh_token = create_refresh_token(payload)

    
    new_session = SessionModel(
        id=str(uuid.uuid4()),
        user_id=user.id,
        email=user.email,
        status="active",
        created_at=datetime.utcnow()
    )
    db.add(new_session)
    db.commit()
    db.refresh(new_session)

    return {
        "access_token": access_token,
        "refresh_token": refresh_token,
        "session_id": new_session.id
    }


def forgot_password_(db: Session, email: str):
    user = db.query(User).filter(User.email == email).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    deactivate_all_sessions(db, user.id)

    payload = {
        "sub": user.id,
        "ph": sha256_hash(user.password),
        "iat": datetime.utcnow(),
        "exp": datetime.utcnow() + timedelta(minutes=10)
    }
    reset_token = jwt.encode(payload, settings.SECRET_KEY, algorithm=settings.ALGORITHM)
    return {"message": "Reset link sent successfully", "reset_token": reset_token}

def reset_password_(db: Session, token: str, new_password: str):
    try:
        decoded = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
    except JWTError:
        raise HTTPException(status_code=400, detail="Invalid or expired token")

    user_id = decoded.get("sub")
    ph_in_token = decoded.get("ph")

    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    if sha256_hash(user.password) != ph_in_token:
        raise HTTPException(status_code=400, detail="Token already used or password updated")

    user.password = hash_password(new_password)
    db.add(user)
    db.commit()

    return {"message": "Password reset successfully"}

def change_password_(db: Session, current_user: User, old_password: str, new_password: str):
    if not pwd_context.verify(old_password, current_user.password):
        raise HTTPException(status_code=400, detail="Old password incorrect")

    current_user.password = hash_password(new_password)
    db.add(current_user)
    db.commit()
    db.refresh(current_user)
    return {"message": "Password changed successfully"}

def logout_(db: Session, session_id: str, current_user: User):
    session = db.query(SessionModel).filter(
        SessionModel.id == session_id, SessionModel.user_id == current_user.id
    ).first()
    if not session:
        raise HTTPException(status_code=404, detail="Session not found")
    if session.status == "inactive":
        raise HTTPException(status_code=400, detail="Session already inactive")

    session.status = "inactive"
    db.add(session)
    db.commit()
    return {"message": "Logged out successfully"}
