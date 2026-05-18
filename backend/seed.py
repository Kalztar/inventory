import uuid
from datetime import date
from sqlalchemy.orm import Session
from sqlalchemy import create_engine
from database import SessionLocal, engine
from models.models import Base, User, Location, Category, InventoryItem, Assignments
import os
from dotenv import load_dotenv

load_dotenv()

host = os.getenv("HOST")
name = os.getenv("NAME")
user = os.getenv("USER")
password = os.getenv("PASSWORD")
port = os.getenv("PORT")
driver = os.getenv("DRIVER")
if not driver:
    raise RuntimeError("DRIVER not set in .env")
driver = driver.replace(" ", "+")

sqlalchemy_url = f"mssql+pyodbc://{user}:{password}@{host}:{port}/{name}?driver={driver}"



def seed_data():
    Base.metadata.create_all(bind=engine)
    session = Session(bind=engine)

    # --- Admin User ---
    admin_user = User(
        id=str(uuid.uuid4()),
        name="System Admin",
        email="admin@example.com",
        department="IT",
        phone="1234567890",
        password="$2b$12$abcdefghijklmnopqrstuv1234567890abcdefghi",
        role="admin",
    )

    # --- Locations ---
    location1 = Location(
        id=str(uuid.uuid4()),
        name="HQ Office",
        building="Main",
        floor="1",
        room="101",
    )

    # --- Categories ---
    category1 = Category(
        id=str(uuid.uuid4()),
        name="Laptops",
        description="Portable computers",
    )

    # --- Inventory Items ---
    item1 = InventoryItem(
        id=str(uuid.uuid4()),
        serial_number="SN-001",
        name="Dell Latitude",
        description="Business laptop",
        type="Electronics",
        status="Available",
        purchase_date=date(2024, 1, 15),
        used_date=None,
        returned_date=None,
        location=location1,
        assigned_user=None,
    )

    item2 = InventoryItem(
        id=str(uuid.uuid4()),
        serial_number="SN-002",
        name="HP EliteBook",
        description="High-performance laptop",
        type="Electronics",
        status="Available",
        purchase_date=date(2024, 2, 20),
        used_date=None,
        returned_date=None,
        location=location1,
        assigned_user=None,
    )

    # --- Assignment Example ---
    assignment1 = Assignments(
        id=str(uuid.uuid4()),
        inventory_item=item1,
        user=admin_user,
        assigned_date=date.today(),
        returned_date=None,
        notes="Initial assignment for testing",
    )

    # Add all to session
    session.add_all([admin_user, location1, category1, item1, item2, assignment1])
    session.commit()
    session.close()
    print("✅ Seed data inserted successfully!")

if __name__ == "__main__":
    seed_data()

