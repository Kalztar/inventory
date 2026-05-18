from sqlalchemy.orm import Session
from models import models
import schema.schema as schema
from utils.security import get_password_hash
from models.models import InventoryItem, UserRoleHistory

def paginate_query(query, offset: int = 0, limit: int = 100, order_by=None):
    """
    Apply ordering, offset, and limit to a SQLAlchemy query.
    """
    if order_by is not None:
        query = query.order_by(order_by)
    else:
        pk = list(query._entity_zero().primary_key)[0]
        query = query.order_by(pk)

    total = query.count()
    items = query.offset(offset).limit(limit).all()

    return {
        "total": total,
        "offset": offset,
        "limit": limit,
        "items": items
    }


def get_user(db: Session, user_id: int):
    return db.query(models.User).filter(models.User.id == user_id).first()

def get_users(db: Session, offset: int = 0, limit: int = 100):
    return (
        db.query(models.User)
        .order_by(models.User.id.asc())
        .offset(offset)
        .limit(limit)
        .all()
    )


def create_user(db: Session, user: schema.UserCreate):
    print("DEBUG ROLE FROM REQUEST:", user.role)
    hashed_password = get_password_hash(user.password)
    db_user = models.User(
        name=user.name,
        email=user.email,
        department=user.department,
        phone=user.phone,
        password=hashed_password,
        role=user.role
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user


def update_user(db: Session, user_id: int, user_update: schema.UserUpdate):
    db_user = get_user(db, user_id)
    if not db_user:
        return None
    
    update_data = user_update.dict(exclude_unset=True)
    if "password" in update_data and update_data["password"]:
        db_user.password = get_password_hash(update_data["password"])
        del update_data["password"]

    for key, value in update_data.items():
        setattr(db_user, key, value)

    db.commit()
    db.refresh(db_user)
    return db_user


def get_user_role_history(db: Session, user_id: int):
    """Return all role history entries for a given user."""
    return (
        db.query(UserRoleHistory)
        .filter(UserRoleHistory.user_id == user_id)
        .order_by(UserRoleHistory.timestamp.desc())
        .all()
    )


def get_location(db: Session, location_id: str):
    return db.query(models.Location).filter(models.Location.id == location_id).first()

def get_locations(db: Session, skip: int = 0, limit: int = 100):
    return paginate_query(db.query(models.Location), skip, limit, models.Location.id)


def create_location(db: Session, location: schema.LocationCreate):
    db_location = models.Location(**location.dict())
    db.add(db_location)
    db.commit()
    db.refresh(db_location)
    return db_location

def update_location(db: Session, location_id: str, location_update: schema.LocationUpdate):
    db_location = get_location(db, location_id)
    if not db_location:
        return None
    
    update_data = location_update.dict(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_location, key, value)

    db.commit()
    db.refresh(db_location)
    return db_location

def get_inventory_item(db: Session, item_id: str):
    return db.query(models.InventoryItem).filter(models.InventoryItem.id == item_id).first()

def get_inventory_items(db: Session, skip: int = 0, limit: int = 10):
    return (
        db.query(InventoryItem)
        .order_by(InventoryItem.id)
        .offset(skip)
        .limit(limit)
        .all()
    )

def create_inventory_item(db: Session, item: schema.InventoryItemCreate):
    db_item = models.InventoryItem(**item.dict())
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item

def update_inventory_item(db: Session, item_id: str, item_update: schema.InventoryItemUpdate):
    db_item = get_inventory_item(db, item_id)
    if not db_item:
        return None
    
    update_data = item_update.dict(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_item, key, value)

    db.commit()
    db.refresh(db_item)
    return db_item

def get_assignment(db: Session, assignment_id: str):
    return db.query(models.Assignments).filter(models.Assignments.id == assignment_id).first()

def get_assignments(db: Session, skip: int = 0, limit: int = 100):
    return (
        db.query(models.Assignments)
        .order_by(models.Assignments.assigned_date)
        .offset(skip)
        .limit(limit)
        .all()
    )


def create_assignment(db: Session, assignment: schema.AssignmentCreate):
    db_assignment = models.Assignments(**assignment.dict())
    db.add(db_assignment)
    db.commit()
    db.refresh(db_assignment)
    return db_assignment

def update_assignment(db: Session, assignment_id: str, assignment_update: schema.AssignmentUpdate):
    db_assignment = get_assignment(db, assignment_id)
    if not db_assignment:
        return None
    
    update_data = assignment_update.dict(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_assignment, key, value)

    db.commit()
    db.refresh(db_assignment)
    return db_assignment

def get_maintenance_record(db: Session, record_id: str):
    return db.query(models.MaintenanceRecord).filter(models.MaintenanceRecord.id == record_id).first()

def get_maintenance_records(db: Session, skip: int = 0, limit: int = 100):
    return paginate_query(db.query(models.MaintenanceRecord), skip, limit, models.MaintenanceRecord.id)


def create_maintenance_record(db: Session, record: schema.MaintenanceRecordCreate):
    db_record = models.MaintenanceRecord(**record.dict())
    db.add(db_record)
    db.commit()
    db.refresh(db_record)
    return db_record

def update_maintenance_record(db: Session, record_id: str, record_update: schema.MaintenanceRecordUpdate):
    db_record = get_maintenance_record(db, record_id)
    if not db_record:
        return None
    
    update_data = record_update.dict(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_record, key, value)

    db.commit()
    db.refresh(db_record)
    return db_record

def get_repair_record(db: Session, record_id: str):
    return db.query(models.RepairRecord).filter(models.RepairRecord.id == record_id).first()

def get_repair_records(db: Session, skip: int = 0, limit: int = 100):
    return paginate_query(db.query(models.RepairRecord), skip, limit, models.RepairRecord.id)


def create_repair_record(db: Session, record: schema.RepairRecordCreate):
    db_record = models.RepairRecord(**record.dict())
    db.add(db_record)
    db.commit()
    db.refresh(db_record)
    return db_record

def get_disposal_record(db: Session, record_id: str):
    return db.query(models.DisposalRecord).filter(models.DisposalRecord.id == record_id).first()

def get_disposal_records(db: Session, skip: int = 0, limit: int = 100):
    return paginate_query(db.query(models.DisposalRecord), skip, limit, models.DisposalRecord.id)


def create_disposal_record(db: Session, record: schema.DisposalRecordCreate):
    db_record = models.DisposalRecord(**record.dict())
    db.add(db_record)
    db.commit()
    db.refresh(db_record)
    return db_record

def update_disposal_record(db: Session, record_id: str, record_update: schema.DisposalRecordUpdate):
    db_record = get_disposal_record(db, record_id)
    if not db_record:
        return None
    
    update_data = record_update.dict(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_record, key, value)

    db.commit()
    db.refresh(db_record)
    return db_record
