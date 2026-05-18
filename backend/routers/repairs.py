from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
import crud
import schema.schema as schema
from database import get_db

router = APIRouter(
    prefix="/repiairs",
    tags=["repairs"],
)

@router.post("/", response_model=schema.RepairRecord)
def create_repair_record(record: schema.RepairRecordCreate, db: Session = Depends(get_db)):
    return crud.create_repair_record(db=db, record=record)

@router.get("/", response_model=list[schema.RepairRecord])
def read_repair_records(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.get_repair_records(db=db, skip=skip, limit=limit)

@router.get("/{record_id}", response_model=schema.RepairRecord)
def read_repair_record(record_id: str, db: Session = Depends(get_db)):
    db_record = crud.get_repair_record(db=db, record_id=record_id)
    if not db_record:
        raise HTTPException(status_code=404, detail="Repair record not found")
    return db_record   

@router.put("/{record_id}", response_model=schema.RepairRecord)
def update_repair_record(record_id: str, record: schema.RepairRecordBase, db: Session = Depends(get_db)):
    db_record = crud.get_repair_record(db=db, record_id=record_id)
    if not db_record:
        raise HTTPException(status_code=404, detail="Repair record not found")
    for key, value in record.dict(exclude_unset=True).items():
        setattr(db_record, key, value)
    db.commit()
    db.refresh(db_record)
    return db_record

@router.delete("/{record_id}")
def delete_repair_record(record_id: str, db: Session = Depends(get_db)):
    db_record = crud.get_repair_record(db=db, record_id=record_id)
    if not db_record:
        raise HTTPException(status_code=404, detail="Repair record not found")
    db.delete(db_record)
    db.commit()
    return {"detail": "Repair record deleted"}

