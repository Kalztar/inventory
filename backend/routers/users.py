from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from auth.auth import require_admin
import schema.schema as schema
import crud
from database import get_db
from models.models import UserRoleHistory
from utils.pagination import paginate_query

router = APIRouter(
    prefix="/users",
    tags=["users"],
)

@router.post("/", response_model=schema.User)
def create_user(user: schema.UserCreate, db: Session = Depends(get_db)):
    return crud.create_user(db=db, user=user)

@router.get("/", response_model=list[schema.User])
def read_all_users(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.get_users(db=db, offset=skip, limit=limit)

@router.get("/{user_id}", response_model=schema.User)
def read_user(user_id: int, db: Session = Depends(get_db)):
    db_user = crud.get_user(db=db, user_id=user_id)
    if not db_user:
        raise HTTPException(status_code=404, detail="User not found")
    return db_user

@router.get("/users", response_model=list[schema.User])
def read_users(db: Session = Depends(get_db), offset: int = 0, limit: int = 100):
    users = crud.get_users(db=db, offset=offset, limit=limit)
    return users


@router.put("/{user_id}", response_model=schema.User)
def update_user_endpoint(
    user_id: int,
    user_update: schema.UserUpdate,
    db: Session = Depends(get_db)
):
    db_user = crud.update_user(db=db, user_id=user_id, user_update=user_update)
    if not db_user:
        raise HTTPException(status_code=404, detail="User not found")
    return db_user


@router.delete("/{user_id}")
def delete_user(user_id: int, db: Session = Depends(get_db)):
    db_user = crud.get_user(db=db, user_id=user_id)
    if not db_user:
        raise HTTPException(status_code=404, detail="User not found")
    db.delete(db_user)
    db.commit()
    return {"detail": "User deleted"}