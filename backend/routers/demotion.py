from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
import crud, schema.schema as schema
from database import get_db
from auth.auth import require_admin
from auth.rbac import ROLE_HIERARCHY

router = APIRouter()

@router.put("/users/{user_id}/demote", response_model=schema.User)
def demote_user(
    user_id: int,
    new_role: str,
    db: Session = Depends(get_db),
    current_user=Depends(require_admin)
):
  
    if new_role not in ROLE_HIERARCHY:
        raise HTTPException(status_code=400, detail=f"Invalid role specified: {new_role}")

    user = crud.get_user(db=db, user_id=user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    if ROLE_HIERARCHY[new_role] >= ROLE_HIERARCHY[user.role]:
        raise HTTPException(
            status_code=400,
            detail=f"Cannot demote {user.role} to {new_role}. Demotion must lower privileges."
        )
    user.role = new_role
    db.commit()
    db.refresh(user)
    return user

