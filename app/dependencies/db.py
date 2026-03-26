
"""
This module provides a database session dependency for FastAPI routes.
"""
from typing import Generator

from sqlalchemy.orm import Session

from app.core.database import SessionLocal


def get_db() -> Generator[Session, None, None]:
    """
    Dependency to provide a SQLAlchemy database session for FastAPI routes.
    Yields:
        Session: A SQLAlchemy session object.
    Ensures the session is closed after use.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
