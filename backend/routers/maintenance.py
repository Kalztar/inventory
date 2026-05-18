from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
import crud
from models import models
import schema.schema as schema
from database import get_db

router = APIRouter(
    prefix="/maintenance",
    tags=["maintenance"],
)

@router.post("/", response_model=schema.MaintenanceRecord)
def create_maintenance_record(record: schema.MaintenanceRecordCreate, db: Session = Depends(get_db)):
    return crud.create_maintenance_record(db=db, record=record) 

@router.get("/", response_model=list[schema.MaintenanceRecord])
def read_maintenance_records(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return db.query(models.MaintenanceRecord).order_by(models.MaintenanceRecord.id).offset(skip).limit(limit).all() 

@router.get("/{record_id}", response_model=schema.MaintenanceRecord)
def read_maintenance_record(record_id: str, db: Session = Depends(get_db)):
    db_record = crud.get_maintenance_record(db=db, record_id=record_id)
    if not db_record:
        raise HTTPException(status_code=404, detail="Maintenance record not found")
    return db_record

@router.put("/{record_id}", response_model=schema.MaintenanceRecord)
def update_maintenance_record(record_id: str, record: schema.MaintenanceRecordBase, db: Session = Depends(get_db)):
    db_record = crud.get_maintenance_record(db=db, record_id=record_id)
    if not db_record:
        raise HTTPException(status_code=404, detail="Maintenance record not found")
    for key, value in record.dict(exclude_unset=True).items():
        setattr(db_record, key, value)
    db.commit()
    db.refresh(db_record)
    return db_record

@router.delete("/{record_id}")
def delete_maintenance_record(record_id: str, db: Session = Depends(get_db)):
    db_record = crud.get_maintenance_record(db=db, record_id=record_id)
    if not db_record:
        raise HTTPException(status_code=404, detail="Maintenance record not found")
    db.delete(db_record)
    db.commit()
    return {"detail": "Maintenance record deleted"}