
"""
This module defines background tasks for booking confirmation and audit logging.
"""
import logging

logger = logging.getLogger(__name__)


def send_booking_confirmation(user_email: str, booking_id: int, room_id: int) -> None:
    """Simulates sending a booking confirmation email."""
    logger.info(
        f"[EMAIL] Sending booking confirmation to {user_email} "
        f"for booking #{booking_id} (Room #{room_id})"
    )
    # In production: integrate with SendGrid, SES, etc.


def log_booking_event(user_id: int, booking_id: int, action: str) -> None:
    """Logs a booking lifecycle event for audit trails."""
    logger.info(
        f"[AUDIT] User #{user_id} performed '{action}' on Booking #{booking_id}"
    )
