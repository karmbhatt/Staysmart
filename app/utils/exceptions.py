
"""
This module defines custom exception classes for HTTP error handling in the API.
"""
from fastapi import HTTPException, status


class NotFoundError(HTTPException):
    """
    Exception raised when a requested resource is not found (HTTP 404).
    """
    def __init__(self, resource: str):
        super().__init__(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"{resource} not found",
        )


class UnauthorizedError(HTTPException):
    """
    Exception raised when a user is not authorized to perform an action (HTTP 403).
    """
    def __init__(self, detail: str = "Not authorized"):
        super().__init__(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=detail,
        )


class ConflictError(HTTPException):
    """
    Exception raised when a conflict occurs, such as a duplicate resource (HTTP 409).
    """
    def __init__(self, detail: str):
        super().__init__(
            status_code=status.HTTP_409_CONFLICT,
            detail=detail,
        )


class BadRequestError(HTTPException):
    """
    Exception raised for bad requests, such as invalid input data (HTTP 400).
    """
    def __init__(self, detail: str):
        super().__init__(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=detail,
        )
