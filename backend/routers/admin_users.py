from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
import crud
from schema import schema
from models.models import User as models
from auth import auth
from database import get_db

router = APIRouter(
    prefix="/admin/users",
    tags=["admin-users"],
)

@router.post("/", response_model=schema.User)
def admin_create_user(user: schema.UserCreate,
                      db: Session = Depends(get_db),
                      current_admin: models.User = Depends(auth.require_role(["admin"]))):
    existing_user = db.query(models.User).filter(models.User.email == user.email).first()
    if existing_user:
        raise HTTPException(status_code=400, detail="Email already registered")
    hashed_pw = auth.get_password_hash(user.password)
    role = getattr(user, "role", None) or "staff"

    db_user = models.User(
        name=user.name,
        email=user.email,
        department=user.department,
        phone=user.phone,
        password=hashed_pw,
        role=role
    )

    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

@router.put("/{user_id}", response_model=schema.User)
def admin_update_user(user_id: int,
                      user_update: schema.UserUpdate,
                      db: Session = Depends(get_db),
                      current_admin: models.User = Depends(auth.require_role(["admin"]))):
    db_user = crud.get_user(db, user_id)
    if not db_user:
        raise HTTPException(status_code=404, detail="User not found")

    update_data = user_update.dict(exclude_unset=True)

    if "password" in update_data and update_data["password"]:
        db_user.password = auth.get_password_hash(update_data["password"])
        del update_data["password"]

    for key, value in update_data.items():
        setattr(db_user, key, value)

    db.commit()
    db.refresh(db_user)
    return db_user
