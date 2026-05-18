from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
import crud, schema.schema as schema
from database import get_db
from auth.auth import require_admin

router = APIRouter()

@router.put("/users/{user_id}/promote", response_model=schema.User)
def promote_user(
    user_id: int,
    new_role: str,
    db: Session = Depends(get_db),
    current_user=Depends(require_admin)
):
    valid_roles = ["user", "staff", "manager", "admin"]
    if new_role not in valid_roles:
        raise HTTPException(status_code=400, detail="Invalid role specified")
    user = crud.get_user(db=db, user_id=user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    user.role = new_role
    db.commit()
    db.refresh(user)
    return user