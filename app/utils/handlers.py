
"""
This module defines exception handler registration for FastAPI applications, including handlers for validation and generic errors.
"""
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from pydantic import ValidationError


def register_exception_handlers(app: FastAPI) -> None:
    """
    Register custom exception handlers for the FastAPI app.
    Handles Pydantic validation errors and generic exceptions.
    Args:
        app (FastAPI): The FastAPI application instance.
    """
    @app.exception_handler(ValidationError)
    async def validation_error_handler(request: Request, exc: ValidationError):
        """
        Handle Pydantic validation errors and return a 422 response.
        Args:
            request (Request): The incoming request.
            exc (ValidationError): The validation error exception.
        Returns:
            JSONResponse: The error response with details.
        """
        return JSONResponse(
            status_code=422,
            content={"detail": exc.errors(), "message": "Validation failed"},
        )

    @app.exception_handler(Exception)
    async def generic_error_handler(request: Request, exc: Exception):
        """
        Handle generic exceptions and return a 500 response.
        Args:
            request (Request): The incoming request.
            exc (Exception): The exception raised.
        Returns:
            JSONResponse: The error response for internal server errors.
        """
        return JSONResponse(
            status_code=500,
            content={"detail": "Internal server error"},
        )
