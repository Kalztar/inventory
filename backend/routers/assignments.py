from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
import crud
from models import models
import schema.schema as schema
from database import get_db
from schema.schema import PaginatedResponse, AssignmentResponse

router = APIRouter(
    prefix="/assignments",
    tags=["assignments"],   
)

@router.post("/", response_model=AssignmentResponse)
def create_assignment(assignment: schema.AssignmentCreate, db: Session = Depends(get_db)):
    return crud.create_assignment(db=db, assignment=assignment)


@router.get("/", response_model=PaginatedResponse[AssignmentResponse])
def read_assignments(skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    assignments = crud.get_assignments(db, skip=skip, limit=limit)
    total = db.query(models.Assignments).count()
    return PaginatedResponse[AssignmentResponse](
        total=total,
        skip=skip,
        limit=limit,
        items=assignments
    )


@router.get("/{assignment_id}", response_model=AssignmentResponse)
def read_assignment(assignment_id: str, db: Session = Depends(get_db)):
    db_assignment = crud.get_assignment(db=db, assignment_id=assignment_id)
    if not db_assignment:
        raise HTTPException(status_code=404, detail="Assignment not found")
    return db_assignment


@router.put("/{assignment_id}", response_model=AssignmentResponse)
def update_assignment(assignment_id: str, assignment: schema.AssignmentUpdate, db: Session = Depends(get_db)):
    db_assignment = crud.update_assignment(db=db, assignment_id=assignment_id, assignment_update=assignment)
    if not db_assignment:
        raise HTTPException(status_code=404, detail="Assignment not found")
    return db_assignment


@router.delete("/{assignment_id}")
def delete_assignment(assignment_id: str, db: Session = Depends(get_db)):
    db_assignment = crud.get_assignment(db=db, assignment_id=assignment_id)
    if not db_assignment:
        raise HTTPException(status_code=404, detail="Assignment not found")
    db.delete(db_assignment)
    db.commit()
    return {"detail": "Assignment deleted"}


