# database.py - SQLAlchemy connection setup

import os
from pathlib import Path
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

# Resolve path to database directory
BASE_DIR = Path(__file__).resolve().parent.parent
DB_DIR = BASE_DIR / "database"
DB_PATH = DB_DIR / "todo.db"

# Ensure the database directory exists
os.makedirs(str(DB_DIR), exist_ok=True)

# Connection string for SQLite
DATABASE_URL = f"sqlite:///{DB_PATH}"

engine = create_engine(
    DATABASE_URL, 
    connect_args={"check_same_thread": False}  # Needed for SQLite in multithreaded environment
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()


def get_db():
    """Dependency for getting a database session."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def init_db() -> None:
    """Create all tables in the database if they do not exist."""
    # Importing models here to register them with Base metadata
    import models
    Base.metadata.create_all(bind=engine)
    print(f"[database] Database initialized at: {DB_PATH}")
