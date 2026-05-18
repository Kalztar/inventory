import os
from dotenv import load_dotenv
from sqlalchemy import engine_from_config, pool
from alembic import context
from models.models import Base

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

config = context.config
config.set_main_option("sqlalchemy.url", sqlalchemy_url)

target_metadata = Base.metadata