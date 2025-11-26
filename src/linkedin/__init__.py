"""LinkedIn API client library for data export."""

from .client import LinkedInClient
from .exceptions import APIError, AuthenticationError, LinkedInError, RateLimitError
from .models import ChangeLogEntry, Connection, Invitation, Message, PaginatedResponse

__all__ = [
    "APIError",
    "AuthenticationError",
    "ChangeLogEntry",
    "Connection",
    "Invitation",
    "LinkedInClient",
    "LinkedInError",
    "Message",
    "PaginatedResponse",
    "RateLimitError",
]

__version__ = "0.1.0"
