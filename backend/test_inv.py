import pytest
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session
from database import SessionLocal, engine
from models.models import Base, User
from main import app
from auth.auth import get_password_hash
from datetime import date

client = TestClient(app)

# -------------------
# Database setup fixture
# -------------------
@pytest.fixture(scope="function", autouse=True)
def setup_db():
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)

# -------------------
# Helpers
# -------------------
def seed_user(db: Session, email: str, password: str, role: str = "staff"):
    hashed_pw = get_password_hash(password)
    user = User(
        name="Test User",
        email=email,
        department="IT",
        phone="123456789",
        password=hashed_pw,
        role=role
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user

def get_token(email: str, password: str):
    response = client.post(
        "/auth/login",
        data={"username": email, "password": password},
        headers={"Content-Type": "application/x-www-form-urlencoded"}
    )
    print("Login response:", response.status_code, response.json())
    return response.json()["access_token"]

def inventory_payload(serial: str, name: str):
    """Helper to build a valid InventoryItemCreate payload without manual ID"""
    return {
        "serial_number": serial,
        "name": name,
        "description": f"{name} description",
        "type": "Electronics",
        "status": "Available",
        "purchase_date": str(date.today())
    }


# -------------------
# Tests
# -------------------
def test_create_inventory_admin():
    db = SessionLocal()
    seed_user(db, "admin@example.com", "password123", role="admin")
    db.close()

    token = get_token("admin@example.com", "password123")
    response = client.post(
        "/inventory",
        json=inventory_payload("SN001", "Laptop"),
        headers={"Authorization": f"Bearer {token}"}
    )
    assert response.status_code == 201
    assert response.json()["name"] == "Laptop"


def test_create_inventory_staff_forbidden():
    db = SessionLocal()
    seed_user(db, "staff@example.com", "password123", role="staff")
    db.close()

    token = get_token("staff@example.com", "password123")
    response = client.post(
        "/inventory",
        json=inventory_payload("SN002", "Monitor"),
        headers={"Authorization": f"Bearer {token}"}
    )
    assert response.status_code == 403

def test_read_inventory_staff_allowed():
    db = SessionLocal()
    seed_user(db, "admin@example.com", "password123", role="admin")
    seed_user(db, "staff@example.com", "password123", role="staff")
    db.close()

    # Admin creates item
    token_admin = get_token("admin@example.com", "password123")
    client.post(
        "/inventory",
        json=inventory_payload("SN003", "Keyboard"),
        headers={"Authorization": f"Bearer {token_admin}"}
    )

    # Staff reads inventory
    token_staff = get_token("staff@example.com", "password123")
    response = client.get("/inventory", headers={"Authorization": f"Bearer {token_staff}"})
    assert response.status_code == 200
    assert any(item["name"] == "Keyboard" for item in response.json())

def test_update_inventory_admin():
    db = SessionLocal()
    seed_user(db, "admin@example.com", "password123", role="admin")
    db.close()

    token = get_token("admin@example.com", "password123")
    # Create item
    create = client.post(
        "/inventory",
        json=inventory_payload("SN004", "Mouse"),
        headers={"Authorization": f"Bearer {token}"}
    )
    item_id = create.json()["id"]

    # Update item
    response = client.put(
        f"/inventory/{item_id}",
        json={
            "name": "Mouse",
            "description": "Updated wireless mouse",
            "type": "Electronics",
            "status": "Available",
            "purchase_date": str(date.today())
        },
        headers={"Authorization": f"Bearer {token}"}
    )
    assert response.status_code == 200
    assert response.json()["description"] == "Updated wireless mouse"

def test_delete_inventory_admin():
    db = SessionLocal()
    seed_user(db, "admin@example.com", "password123", role="admin")
    db.close()

    token = get_token("admin@example.com", "password123")
    # Create item
    create = client.post(
        "/inventory",
        json=inventory_payload("SN005", "Printer"),
        headers={"Authorization": f"Bearer {token}"}
    )
    item_id = create.json()["id"]

    # Delete item
    response = client.delete(f"/inventory/{item_id}", headers={"Authorization": f"Bearer {token}"})
    assert response.status_code == 204

    # Verify deletion
    response = client.get(f"/inventory/{item_id}", headers={"Authorization": f"Bearer {token}"})
    assert response.status_code == 404
