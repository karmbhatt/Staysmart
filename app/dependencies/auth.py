
"""
This module provides authentication dependencies for FastAPI routes, including user and admin authentication.
"""
from fastapi import Depends
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.orm import Session

from app.core.security import decode_token
from app.dependencies.db import get_db
from app.models.user import User
from app.utils.exceptions import UnauthorizedError

bearer_scheme = HTTPBearer()


def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(bearer_scheme),
    db: Session = Depends(get_db),
) -> User:
    """
    Dependency to get the currently authenticated user from the JWT token.
    Args:
        credentials (HTTPAuthorizationCredentials): The HTTP Bearer token credentials.
        db (Session): Database session dependency.
    Returns:
        User: The authenticated user object.
    Raises:
        UnauthorizedError: If the token is invalid, expired, or user not found.
    """
    token = credentials.credentials
    payload = decode_token(token)
    if not payload:
        raise UnauthorizedError("Invalid or expired token")

    user = db.query(User).filter(User.id == payload.get("user_id")).first()
    if not user:
        raise UnauthorizedError("User not found")
    return user


def get_admin_user(current_user: User = Depends(get_current_user)) -> User:
    """
    Dependency to ensure the current user has admin privileges.
    Args:
        current_user (User): The currently authenticated user.
    Returns:
        User: The admin user object.
    Raises:
        UnauthorizedError: If the user is not an admin.
    """
    if current_user.role != "admin":
        raise UnauthorizedError("Admin access required")
    return current_user
