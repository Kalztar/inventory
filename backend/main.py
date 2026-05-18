from fastapi import FastAPI
from models.models import Base
from database import engine
from routers import users, locations, inventory, assignments, maintenance, repairs, disposals, auth, demo_promo
from fastapi.middleware.cors import CORSMiddleware

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Helpdesk & Desktop Support Inventory API")


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(users.router)
app.include_router(demo_promo.router)
app.include_router(locations.router)
app.include_router(inventory.router)
app.include_router(assignments.router)
app.include_router(maintenance.router)
app.include_router(repairs.router)
app.include_router(disposals.router)

