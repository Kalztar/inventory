from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from datetime import date

from database import get_db
from models.models import InventoryItem
from schema.schema import InventoryItemCreate, InventoryItemUpdate, InventoryItemResponse
from auth.auth import get_current_user, require_admin, require_staff, require_manager

router = APIRouter(prefix="/inventory", tags=["inventory"])

# -------------------
# Create Inventory Item
# -------------------
@router.post("/", response_model=InventoryItemResponse, status_code=201)
def create_inventory(
    item: InventoryItemCreate,
    db: Session = Depends(get_db),
    current_user=Depends(require_admin)
):
    if current_user.role != "admin":
        raise HTTPException(status_code=403, detail="Not authorized")

    db_item = InventoryItem(**item.model_dump())
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item

# -------------------
# Read All Inventory Items
# -------------------
@router.get("/", response_model=List[InventoryItemResponse])
def read_inventory(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user=Depends(require_staff),
    order_by: str = "id"
):
    query = db.query(InventoryItem)
    if order_by == "name":
        query = query.order_by(InventoryItem.name)
    else:
        query = query.order_by(InventoryItem.id)

    items = query.offset(skip).limit(limit).all()
    return items


# -------------------
# Read Single Inventory Item
# -------------------
@router.get("/{item_id}", response_model=InventoryItemResponse)
def read_inventory_item(
    item_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(require_manager)
):
    item = db.query(InventoryItem).filter(InventoryItem.id == item_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    return item

# -------------------
# Update Inventory Item
# -------------------
@router.put("/{item_id}", response_model=InventoryItemResponse)
def update_inventory(
    item_id: int,
    item: InventoryItemUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(require_manager)
):
    if current_user.role != "admin":
        raise HTTPException(status_code=403, detail="Not authorized")

    db_item = db.query(InventoryItem).filter(InventoryItem.id == item_id).first()
    if not db_item:
        raise HTTPException(status_code=404, detail="Item not found")

    for key, value in item.model_dump(exclude_unset=True).items():
        setattr(db_item, key, value)

    db.commit()
    db.refresh(db_item)
    return db_item

# -------------------
# Delete Inventory Item
# -------------------
@router.delete("/{item_id}", status_code=204)
def delete_inventory(
    item_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(require_manager)
):
    if current_user.role != "admin":
        raise HTTPException(status_code=403, detail="Not authorized")

    db_item = db.query(InventoryItem).filter(InventoryItem.id == item_id).first()
    if not db_item:
        raise HTTPException(status_code=404, detail="Item not found")

    db.delete(db_item)
    db.commit()
    return None
