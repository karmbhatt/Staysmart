
"""
This module defines authentication API endpoints for user registration and login.
"""
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.dependencies.db import get_db
from app.schemas.user import Token, UserCreate, UserResponse
from app.services.auth_service import login_user, register_user

router = APIRouter(prefix="/auth", tags=["Auth"])


class LoginRequest(UserCreate):
    """
    Request schema for user login, inherits from UserCreate.
    """
    pass


@router.post("/register", response_model=UserResponse, status_code=201)
def register(data: UserCreate, db: Session = Depends(get_db)):
    """
    Register a new user.
    Args:
        data (UserCreate): The user registration data.
        db (Session): Database session dependency.
    Returns:
        User: The created user object.
    """
    return register_user(db, data)


@router.post("/login", response_model=Token)
def login(data: LoginRequest, db: Session = Depends(get_db)):
    """
    Authenticate a user and return a JWT token.
    Args:
        data (LoginRequest): The login credentials.
        db (Session): Database session dependency.
    Returns:
        Token: The authentication token.
    """
    return login_user(db, data.email, data.password)
