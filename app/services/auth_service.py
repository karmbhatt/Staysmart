
"""
This module provides authentication-related business logic, including user registration and login.
"""
from sqlalchemy.orm import Session

from app.core.security import create_access_token, get_password_hash, verify_password
from app.models.user import User
from app.schemas.user import Token, UserCreate
from app.utils.exceptions import BadRequestError, UnauthorizedError


def register_user(db: Session, data: UserCreate) -> User:
    """
    Register a new user in the database.
    Args:
        db (Session): Database session dependency.
        data (UserCreate): The user registration data.
    Returns:
        User: The created user object.
    Raises:
        BadRequestError: If the email is already registered.
    """
    existing = db.query(User).filter(User.email == data.email).first()
    if existing:
        raise BadRequestError("Email already registered")
    user = User(
        email=data.email,
        hashed_password=get_password_hash(data.password),
        role="user",
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


def login_user(db: Session, email: str, password: str) -> Token:
    """
    Authenticate a user and return a JWT token if credentials are valid.
    Args:
        db (Session): Database session dependency.
        email (str): The user's email.
        password (str): The user's password.
    Returns:
        Token: The authentication token.
    Raises:
        UnauthorizedError: If credentials are invalid.
    """
    user = db.query(User).filter(User.email == email).first()
    if not user or not verify_password(password, user.hashed_password):
        raise UnauthorizedError("Invalid credentials")
    token = create_access_token({"user_id": user.id, "role": user.role})
    return Token(access_token=token)
