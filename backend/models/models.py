from typing import Optional
from pydantic import BaseModel, Field
from sqlalchemy import DateTime, String, Date, Integer, ForeignKey, DECIMAL, Text
from sqlalchemy.orm import relationship, Mapped, mapped_column
from sqlalchemy.ext.declarative import declarative_base
from decimal import Decimal
from datetime import datetime

Base = declarative_base()

# -------------------
# Location & Category Schemas
# -------------------
class Location(Base):
    __tablename__ = "locations"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    description: Mapped[str | None] = mapped_column(String(255))
    building: Mapped[str | None] = mapped_column(String(100))
    floor: Mapped[str | None] = mapped_column(String(50))
    room: Mapped[str | None] = mapped_column(String(100))
    province: Mapped[str | None] = mapped_column(String(100))
    island: Mapped[str | None] = mapped_column(String(100))

    inventory_items = relationship("InventoryItem", back_populates="location")


# -------------------
# Category
# -------------------
class Category(Base):
    __tablename__ = "categories"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    description: Mapped[str | None] = mapped_column(String(255))

    inventory_items = relationship("InventoryItem", back_populates="category")



# -------------------
# Inventory Item
# -------------------
class InventoryItem(Base):
    __tablename__ = "inventory_items"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True, autoincrement=True)
    serial_number: Mapped[str] = mapped_column(String(100), unique=True, index=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    description: Mapped[str | None] = mapped_column(Text)
    type: Mapped[str] = mapped_column(String(50))
    status: Mapped[str] = mapped_column(String(50))
    purchase_date: Mapped[Date | None] = mapped_column(Date)
    used_date: Mapped[Date | None] = mapped_column(Date)
    returned_date: Mapped[Date | None] = mapped_column(Date)

    location_id: Mapped[int | None] = mapped_column(Integer, ForeignKey("locations.id"))
    assigned_user_id: Mapped[int | None] = mapped_column(Integer, ForeignKey("users.id"))
    category_id: Mapped[int | None] = mapped_column(Integer, ForeignKey("categories.id"))
    category = relationship("Category", back_populates="inventory_items")

    location = relationship("Location", back_populates="inventory_items")
    assigned_user = relationship("User", back_populates="inventory_items")
    assignments = relationship("Assignments", back_populates="inventory_item")
    maintenance_records = relationship("MaintenanceRecord", back_populates="inventory_item")
    repair_records = relationship("RepairRecord", back_populates="inventory_item")
    disposal_records = relationship("DisposalRecord", back_populates="inventory_item")


# -------------------
# Assignment
# -------------------
class Assignments(Base):
    __tablename__ = "assignments"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True, autoincrement=True)
    inventory_item_id: Mapped[int] = mapped_column(Integer, ForeignKey("inventory_items.id"))
    user_id: Mapped[int] = mapped_column(Integer, ForeignKey("users.id"))
    assigned_date: Mapped[Date | None] = mapped_column(Date)
    returned_date: Mapped[Date | None] = mapped_column(Date)
    notes: Mapped[str | None] = mapped_column(Text)

    inventory_item = relationship("InventoryItem", back_populates="assignments")
    user = relationship("User", back_populates="assignments")


# -------------------
# Maintenance Record
# -------------------
class MaintenanceRecord(Base):
    __tablename__ = "maintenance_records"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True, autoincrement=True)
    inventory_item_id: Mapped[int] = mapped_column(Integer, ForeignKey("inventory_items.id"))
    maintenance_type: Mapped[str] = mapped_column(String(50))
    description: Mapped[str | None] = mapped_column(Text)
    performed_by: Mapped[str] = mapped_column(String(100))
    maintenance_date: Mapped[Date | None] = mapped_column(Date)
    next_due_date: Mapped[Date | None] = mapped_column(Date)
    status: Mapped[str] = mapped_column(String(50))

    inventory_item = relationship("InventoryItem", back_populates="maintenance_records")


# -------------------
# Repair Record
# -------------------
class RepairRecord(Base):
    __tablename__ = "repair_records"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True, autoincrement=True)
    inventory_item_id: Mapped[int] = mapped_column(Integer, ForeignKey("inventory_items.id"))
    issue_reported: Mapped[str | None] = mapped_column(Text)
    repair_description: Mapped[str | None] = mapped_column(Text)
    repaired_by: Mapped[str] = mapped_column(String(100))
    repair_date: Mapped[Date | None] = mapped_column(Date)
    cost: Mapped[Decimal | None] = mapped_column(DECIMAL(10, 2))
    status: Mapped[str] = mapped_column(String(50))

    inventory_item = relationship("InventoryItem", back_populates="repair_records")


# -------------------
# Disposal Record
# -------------------
class DisposalRecord(Base):
    __tablename__ = "disposal_records"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True, autoincrement=True)
    inventory_item_id: Mapped[int] = mapped_column(Integer, ForeignKey("inventory_items.id"))
    disposal_date: Mapped[Date | None] = mapped_column(Date)
    reason: Mapped[str | None] = mapped_column(Text)
    disposed_by: Mapped[str] = mapped_column(String(100))
    notes: Mapped[str | None] = mapped_column(Text)

    inventory_item = relationship("InventoryItem", back_populates="disposal_records")


#-------------------
# User Role History
#-------------------
class UserRoleHistory(Base):
    __tablename__ = "user_role_history"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(Integer, ForeignKey("users.id"))
    old_role: Mapped[str] = mapped_column(String(50))
    new_role: Mapped[str] = mapped_column(String(50))
    changed_by: Mapped[int] = mapped_column(Integer, ForeignKey("users.id"))
    changed_at: Mapped[datetime] = mapped_column(DateTime)
    timestamp: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    user = relationship(
        "User",
        foreign_keys=[user_id],
        back_populates="role_changes"
    )
    admin = relationship(
        "User",
        foreign_keys=[changed_by],
        back_populates="role_changes_made"
    )

# -------------------
# User
# -------------------
class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    email: Mapped[str] = mapped_column(String(255), unique=True, index=True)
    department: Mapped[str | None] = mapped_column(String(100))
    phone: Mapped[str | None] = mapped_column(String(20))
    password: Mapped[str] = mapped_column(String(255), nullable=False)
    role: Mapped[str] = mapped_column(String(50), nullable=False)

    assignments = relationship("Assignments", back_populates="user")
    inventory_items = relationship("InventoryItem", back_populates="assigned_user")

    role_changes = relationship(
        "UserRoleHistory",
        back_populates="user",
        foreign_keys=[UserRoleHistory.user_id]
    )
    role_changes_made = relationship(
        "UserRoleHistory",
        back_populates="admin",
        foreign_keys=[UserRoleHistory.changed_by]
    )