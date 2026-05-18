from pydantic import BaseModel, Field
from pydantic.generics import GenericModel
from typing import Optional, TypeVar, List, Generic
from datetime import datetime, date

T = TypeVar("T")

class PaginatedResponse(GenericModel, Generic[T]):
    total: int
    skip: int
    limit: int
    items: List[T]

# -------------------
# User Schemas
# -------------------
class UserBase(BaseModel):
    name: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    department: Optional[str] = Field(None, max_length=100)
    phone: Optional[str] = Field(None, max_length=20)
    role: str = Field(..., max_length=50)

class UserCreate(UserBase):
    password: str = Field(..., min_length=8, max_length=72)

class UserUpdate(BaseModel):
    name: Optional[str] = Field(None, max_length=100)
    email: Optional[str] = Field(None, max_length=255)
    department: Optional[str] = Field(None, max_length=100)
    phone: Optional[str] = Field(None, max_length=20)
    password: Optional[str] = Field(None, min_length=8, max_length=72)
    role: Optional[str] = Field(None, max_length=50)

class User(UserBase):
    id: int

    class Config:
        from_attributes = True

        
class UserRoleHistory(BaseModel):
    id: int
    user_id: int
    changed_by: int
    old_role: str
    new_role: str
    timestamp: datetime

    class Config:
        from_attributes = True


class LoginForm(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., min_length=8, max_length=72)

# -------------------
# Assignment Schemas
# -------------------
class AssignmentBase(BaseModel):
    user_id: int
    inventory_item_id: int
    assigned_date: date

class AssignmentCreate(AssignmentBase):
    pass  # id is auto-generated

class AssignmentUpdate(BaseModel):
    user_id: Optional[int] = None
    inventory_item_id: Optional[int] = None
    assigned_date: Optional[date] = None
    returned_date: Optional[date] = None
    notes: Optional[str] = None

class AssignmentResponse(BaseModel):
    id: int
    inventory_item_id: int
    user_id: int
    assigned_date: date
    returned_date: Optional[date] = None
    notes: Optional[str] = None

    class Config:
        from_attributes = True

# -------------------
# Repair Schemas
# -------------------
class RepairRecordBase(BaseModel):
    inventory_item_id: int
    reported_by: int
    description: str = Field(..., max_length=500)
    reported_at: datetime

class RepairRecordCreate(RepairRecordBase):
    pass  # id auto-generated

class RepairRecordUpdate(BaseModel):
    description: Optional[str] = Field(None, max_length=500)
    reported_at: Optional[datetime] = None

class RepairRecord(RepairRecordBase):
    id: int

    class Config:
        from_attributes = True

# -------------------
# Maintenance Schemas
# -------------------
class MaintenanceRecordBase(BaseModel):
    inventory_item_id: int
    maintenance_type: str
    description: Optional[str] = None
    performed_by: str
    maintenance_date: date
    next_due_date: Optional[date] = None
    status: str

class MaintenanceRecordCreate(MaintenanceRecordBase):
    pass  # id auto-generated

class MaintenanceRecordUpdate(BaseModel):
    maintenance_type: Optional[str] = None
    description: Optional[str] = None
    performed_by: Optional[str] = None
    maintenance_date: Optional[date] = None
    next_due_date: Optional[date] = None
    status: Optional[str] = None

class MaintenanceRecord(MaintenanceRecordBase):
    id: int

    class Config:
        from_attributes = True

# -------------------
# Disposal Schemas
# -------------------
class DisposalRecordBase(BaseModel):
    inventory_item_id: int
    disposed_by: str
    reason: str = Field(..., max_length=255)
    disposed_at: datetime

class DisposalRecordCreate(DisposalRecordBase):
    pass  # id auto-generated

class DisposalRecordUpdate(BaseModel):
    reason: Optional[str] = Field(None, max_length=255)
    disposed_at: Optional[datetime] = None

class DisposalRecord(DisposalRecordBase):
    id: int

    class Config:
        from_attributes = True

# -------------------
# Location & Category Schemas
# -------------------
class LocationBase(BaseModel):
    name: str = Field(..., max_length=100)
    description: Optional[str] = Field(None, max_length=255)

class LocationCreate(LocationBase):
    pass  # id auto-generated

class LocationUpdate(BaseModel):
    name: Optional[str] = Field(None, max_length=100)
    description: Optional[str] = Field(None, max_length=255)

class Location(LocationBase):
    id: int

    class Config:
        from_attributes = True

class CategoryBase(BaseModel):
    name: str = Field(..., max_length=100)
    description: Optional[str] = Field(None, max_length=255)

class CategoryCreate(CategoryBase):
    pass  # id auto-generated

class CategoryUpdate(BaseModel):
    name: Optional[str] = Field(None, max_length=100)
    description: Optional[str] = Field(None, max_length=255)

class Category(CategoryBase):
    id: int

    class Config:
        from_attributes = True

class CategoryResponse(BaseModel):
    id: int
    name: str
    description: Optional[str]

    class Config:
        from_attributes = True

# -------------------
# Inventory Schemas
# -------------------
class InventoryItemBase(BaseModel):
    name: str = Field(..., max_length=100)
    description: Optional[str] = Field(None, max_length=500)

class InventoryItemCreate(InventoryItemBase):
    serial_number: str = Field(..., max_length=100)
    type: str = Field(..., max_length=50)
    status: str = Field(..., max_length=50)
    purchase_date: date
    location_id: Optional[int] = None
    assigned_user_id: Optional[int] = None
    category_id: Optional[int] = None

class InventoryItemUpdate(BaseModel):
    name: Optional[str] = Field(None, max_length=100)
    description: Optional[str] = Field(None, max_length=500)
    type: Optional[str] = Field(None, max_length=50)
    status: Optional[str] = Field(None, max_length=50)
    purchase_date: Optional[date] = None
    used_date: Optional[date] = None
    returned_date: Optional[date] = None
    location_id: Optional[int] = None
    assigned_user_id: Optional[int] = None
    category_id: Optional[int] = None

class InventoryItemResponse(BaseModel):
    id: int
    serial_number: str
    name: str
    description: Optional[str] = None
    type: str
    status: str
    purchase_date: date
    used_date: Optional[date] = None
    returned_date: Optional[date] = None

    location_id: Optional[int] = None
    assigned_user_id: Optional[int] = None
    category_id: Optional[int] = None
    category: Optional[CategoryResponse] = None

    class Config:
        from_attributes = True
