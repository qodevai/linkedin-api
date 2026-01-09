"""Utility functions for LinkedIn data processing."""


def normalize_linkedin_url(url: str | None) -> str | None:
    """Normalize a LinkedIn profile URL for consistency.

    Converts URLs to lowercase, removes trailing slashes, and validates
    that the URL is a LinkedIn URL.

    Args:
        url: A LinkedIn profile URL or None.

    Returns:
        Normalized URL string, or None if the input is None or not a valid LinkedIn URL.

    Examples:
        >>> normalize_linkedin_url("https://www.LinkedIn.com/in/johndoe/")
        'https://www.linkedin.com/in/johndoe'
        >>> normalize_linkedin_url("https://example.com")
        None
        >>> normalize_linkedin_url(None)
        None
    """
    if not url:
        return None

    url = url.strip().lower().rstrip("/")

    if "linkedin.com" not in url:
        return None

    return url
