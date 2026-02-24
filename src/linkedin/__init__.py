"""LinkedIn API client library for data export."""

from .client import LinkedInClient
from .exceptions import APIError, AuthenticationError, LinkedInError, RateLimitError
from .models import ChangeLogEntry, Connection, Invitation, Message, PaginatedResponse
from .utils import normalize_linkedin_url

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
    "normalize_linkedin_url",
]

__version__ = "0.3.0"
