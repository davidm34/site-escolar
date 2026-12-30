import os 
from doentv import load_dotenv

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmarker, declarative_base

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

engine = create_engine(DATABASE_URL)

if not DATABASE_URL:
    raise ValueError("DATABASE URL não encontrado")


SessionLocal = sessionmarker(
    auto_flush = False,
    auto_complete = False,
    bind = engine,
)

Base = declarative_base()


def get_db():
    db = SessionLocal()

    try:
        yield db
    finally: 
        db.close()