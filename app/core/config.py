
"""
This module provides application configuration using Pydantic BaseSettings.
"""
from pydantic_settings import BaseSettings



class Settings(BaseSettings):
    """
    Application settings loaded from environment variables or defaults.
    Attributes:
        DATABASE_URL (str): Database connection URL.
        SECRET_KEY (str): Secret key for JWT and security.
        ALGORITHM (str): Algorithm for JWT encoding.
        ACCESS_TOKEN_EXPIRE_MINUTES (int): Token expiration time in minutes.
    """
    DATABASE_URL: str = "postgresql://postgres:1234@db:5432/hotelmanagement"
    SECRET_KEY: str = "change-this-secret-key-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30

    class Config:
        env_file = ".env"


settings = Settings()
