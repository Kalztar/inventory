ROLE_HIERARCHY = {
    'admin': 3,
    'manager': 2,
    'staff': 1,
    'user': 0
}

def has_permission(user_role: str, required_role: str) -> bool:
    return ROLE_HIERARCHY.get(user_role, -1) >= ROLE_HIERARCHY.get(required_role, -1)

from fastapi import Depends, HTTPException, status
from auth.auth import get_current_user
from models.models import User

def require_min_role(required_role: str):
    def role_checker(current_user: User = Depends(get_current_user)):
        if not has_permission(current_user.role, required_role):
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Insufficient permissions"
            )
        return current_user
    return role_checker

require_staff = require_min_role('staff')
require_manager = require_min_role('manager')
require_admin = require_min_role('admin')