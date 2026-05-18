from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
import crud
import schema.schema as schema
from database import get_db

router = APIRouter(
    prefix="/disposals",
    tags=["disposals"],
)

@router.post("/", response_model=schema.DisposalRecord)
def create_disposal_record(record: schema.DisposalRecordCreate, db: Session = Depends(get_db)):
    return crud.create_disposal_record(db=db, record=record)

@router.get("/", response_model=list[schema.DisposalRecord])
def read_disposal_records(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.get_disposal_records(db=db, skip=skip, limit=limit)

@router.get("/{record_id}", response_model=schema.DisposalRecord)
def read_disposal_record(record_id: str, db: Session = Depends(get_db)):
    db_record = crud.get_disposal_record(db=db, record_id=record_id)
    if not db_record:
        raise HTTPException(status_code=404, detail="Disposal record not found")
    return db_record

@router.put("/{record_id}", response_model=schema.DisposalRecord)
def update_disposal_record(record_id: str, record: schema.DisposalRecordBase, db: Session = Depends(get_db)):
    db_record = crud.get_disposal_record(db=db, record_id=record_id)
    if not db_record:
        raise HTTPException(status_code=404, detail="Disposal record not found")
    for key, value in record.dict(exclude_unset=True).items():
        setattr(db_record, key, value)
    db.commit()
    db.refresh(db_record)
    return db_record

@router.delete("/{record_id}")
def delete_disposal_record(record_id: str, db: Session = Depends(get_db)):
    db_record = crud.get_disposal_record(db=db, record_id=record_id)
    if not db_record:
        raise HTTPException(status_code=404, detail="Disposal record not found")
    db.delete(db_record)
    db.commit()
    return {"detail": "Disposal record deleted"}

