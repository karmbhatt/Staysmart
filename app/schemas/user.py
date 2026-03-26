
"""
This module defines Pydantic schemas for user creation, response, and authentication tokens.
"""
from datetime import datetime
from pydantic import BaseModel, EmailStr, Field


class UserCreate(BaseModel):
    """
    Schema for creating a user, including email and password validation.
    """
    email: EmailStr
    password: str = Field(min_length=6, max_length=72)


class UserResponse(BaseModel):
    """
    Schema for returning user information in API responses.
    """
    id: int
    email: EmailStr
    role: str
    created_at: datetime

    model_config = {"from_attributes": True}


class Token(BaseModel):
    """
    Schema for authentication tokens returned after login.
    """
    access_token: str
    token_type: str = "bearer"


class TokenData(BaseModel):
    """
    Schema for the data stored in authentication tokens.
    """
    user_id: int
    role: str