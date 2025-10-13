import uuid
from sqlalchemy.orm import Session
from src.models.role import Role
from src.models.permission import Permission
from src.models.user import User
from src.services.auth import hash_password

SUPERADMIN_USERNAME = "superadmin"
SUPERADMIN_PASSWORD = "superadmin123"
SUPERADMIN_EMAIL = "superadmin@example.com"

def seed_roles(db: Session):
    roles = ["super_admin", "workspace_owner", "it_admin", "employee"]
    for role_name in roles:
        existing = db.query(Role).filter(Role.name == role_name).first()
        if not existing:
            db.add(Role(id=str(uuid.uuid4()), name=role_name))
    db.commit()

def seed_permissions(db: Session):
    permissions = [
        {"name": "Create User", "endpoint": "/auth/register", "method": "POST"},
        {"name": "Login", "endpoint": "/auth/login", "method": "POST"},
    ]
    for perm in permissions:
        existing = db.query(Permission).filter(Permission.name == perm["name"]).first()
        if not existing:
            db.add(Permission(
                id=str(uuid.uuid4()),
                name=perm["name"],
                api_endpoint=perm["endpoint"],
                method=perm["method"]
            ))
    db.commit()

def seed_super_admin(db: Session):
    superadmin_role = db.query(Role).filter(Role.name == "super_admin").first()
    if not superadmin_role:
        raise Exception("Super Admin role must exist before creating user")

    existing = db.query(User).filter(User.username == SUPERADMIN_USERNAME).first()
    if not existing:
        db.add(User(
            id=str(uuid.uuid4()),
            username=SUPERADMIN_USERNAME,
            email=SUPERADMIN_EMAIL,
            password=hash_password(SUPERADMIN_PASSWORD),
            role_id=superadmin_role.id,
            created_by="system",
            gender="Not Specified",       
            date_of_joining="2025-01-01", 
            department="Admin",           
            designation="Super Admin",
            age=30                    
         
        ))
    db.commit()

def run_seeds(db: Session):
    seed_roles(db)
    seed_permissions(db)
    seed_super_admin(db)
