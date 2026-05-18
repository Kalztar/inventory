from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
import crud, schema.schema as schema
from database import get_db
from auth.auth import require_admin
from auth.rbac import ROLE_HIERARCHY
from models.models import UserRoleHistory

router = APIRouter(
    prefix="/demo-promo",
    tags=["demo-promo"],
)

@router.put("/users/{user_id}/role", response_model=schema.User)
def update_user_role(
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

    if not user.role or user.role not in ROLE_HIERARCHY:
        raise HTTPException(status_code=400, detail="User has invalid current role")

    current_level = ROLE_HIERARCHY[user.role]
    new_level = ROLE_HIERARCHY[new_role]

    if new_level == current_level:
        raise HTTPException(status_code=400, detail=f"User is already {new_role}")

    action = "promoted" if new_level > current_level else "demoted"

    role_log = UserRoleHistory(
        user_id=user.id,
        old_role=user.role,
        new_role=new_role,
        changed_by=current_user.id
    )
    db.add(role_log)

    user.role = new_role
    db.commit()
    db.refresh(user)

    return {
        "id": user.id,
        "name": user.name,
        "email": user.email,
        "department": user.department,
        "phone": user.phone,
        "role": user.role,
        "message": f"User {action} from {user.role} to {new_role}"
    }
    
    
@router.get("/{user_id}/role-history", response_model=list[schema.UserRoleHistory])
def read_user_role_history(user_id: int, db: Session = Depends(get_db)):
    history = crud.get_user_role_history(db=db, user_id=user_id)
    if history is None:
        raise HTTPException(status_code=404, detail="User not found")
    return history


@router.get("/role-history/", response_model=list[schema.UserRoleHistory])
def get_all_role_history(
    user_id: int | None = Query(None, description="Filter by user ID"),
    changed_by: int | None = Query(None, description="Filter by the ID of the admin who made the change"),
    start_date: str | None = Query(None, description="Filter from this date (YYYY-MM-DD)"),
    end_date: str | None = Query(None, description="Filter up to this date (YYYY-MM-DD)"),
    db: Session = Depends(get_db),
    create_user = Depends(require_admin)
    ):
    query = db.query(UserRoleHistory)
    if user_id is not None:
        query = query.filter(UserRoleHistory.user_id == user_id)
    if changed_by is not None:
        query = query.filter(UserRoleHistory.changed_by == changed_by)
    if start_date is not None:
        query = query.filter(UserRoleHistory.timestamp >= start_date)
    if end_date is not None:
        query = query.filter(UserRoleHistory.timestamp <= end_date)
    history = query.order_by(UserRoleHistory.timestamp.desc()).all()
    if not history:
        raise HTTPException(status_code=404, detail="No role history found")
    return history


