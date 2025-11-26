"""LinkedIn API client library for data export."""

from .client import LinkedInClient
from .exceptions import APIError, AuthenticationError, LinkedInError, RateLimitError
from .models import ChangeLogEntry, Connection, Invitation, Message, PaginatedResponse

__all__ = [
    # Client
    "LinkedInClient",
    # Exceptions
    "LinkedInError",
    "AuthenticationError",
    "RateLimitError",
    "APIError",
    # Models
    "Connection",
    "Invitation",
    "Message",
    "ChangeLogEntry",
    "PaginatedResponse",
]

__version__ = "0.1.0"
