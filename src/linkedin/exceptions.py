"""Custom exceptions for LinkedIn API client."""


class LinkedInError(Exception):
    """Base exception for all LinkedIn API errors."""

    pass


class AuthenticationError(LinkedInError):
    """Raised when authentication fails (invalid or expired token)."""

    pass


class RateLimitError(LinkedInError):
    """Raised when API rate limit is exceeded."""

    def __init__(self, message: str = "Rate limit exceeded", retry_after: int | None = None):
        super().__init__(message)
        self.retry_after = retry_after


class APIError(LinkedInError):
    """Raised for general API errors."""

    def __init__(self, message: str, status_code: int | None = None):
        super().__init__(message)
        self.status_code = status_code
