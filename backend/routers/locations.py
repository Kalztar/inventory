from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
import crud
import schema.schema as schema
from database import get_db

router = APIRouter(
    prefix="/locations",    
    tags=["locations"],
)

@router.post("/", response_model=schema.Location)
def create_location(location: schema.LocationCreate, db: Session = Depends(get_db)):
    return crud.create_location(db=db, location=location)

@router.get("/", response_model=list[schema.Location])
def read_locations(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.get_locations(db=db, skip=skip, limit=limit)

@router.get("/{location_id}", response_model=schema.Location)
def read_location(location_id: str, db: Session = Depends(get_db)):
    db_location = crud.get_location(db=db, location_id=location_id)
    if not db_location:
        raise HTTPException(status_code=404, detail="Location not found")
    return db_location

@router.put("/{location_id}", response_model=schema.Location)
def update_location(location_id: str, location: schema.LocationBase, db: Session = Depends(get_db)):
    db_location = crud.get_location(db=db, location_id=location_id)
    if not db_location:
        raise HTTPException(status_code=404, detail="Location not found")
    for key, value in location.dict(exclude_unset=True).items():
        setattr(db_location, key, value)
    db.commit()
    db.refresh(db_location)
    return db_location

@router.delete("/{location_id}")
def delete_location(location_id: str, db: Session = Depends(get_db)):
    db_location = crud.get_location(db=db, location_id=location_id)
    if not db_location:
        raise HTTPException(status_code=404, detail="Location not found")
    db.delete(db_location)
    db.commit()
    return {"detail": "Location deleted"}