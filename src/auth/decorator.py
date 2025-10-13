from fastapi import Depends, HTTPException, Request
from sqlalchemy.orm import Session
from src.models.role_permission import RolePermission
from src.models.permission import Permission
from src.database.database import get_db
from src.models.user import User
from src.auth.dependencies import get_current_user

def require_role_permission(endpoint_name: str):
 
    def wrapper(
        request: Request,
        current_user: User = Depends(get_current_user),
        db: Session = Depends(get_db)
    ):
        role_perms = db.query(RolePermission).filter_by(role_id=current_user.role_id).all()
        perm_ids = [rp.permission_id for rp in role_perms]
        allowed_permissions = db.query(Permission).filter(Permission.id.in_(perm_ids)).all()
        allowed_tuples = [(p.api_endpoint, p.method.upper()) for p in allowed_permissions]
        if (endpoint_name, request.method.upper()) not in allowed_tuples:
            raise HTTPException(status_code=403, detail="You don't have access to this endpoint")
        return True

    return wrapper
