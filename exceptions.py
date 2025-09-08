# exceptions.py
class APIError(Exception):
    """Base exception for all API-related errors."""
    pass

class NotFoundError(APIError):
    """Raised when a resource (e.g., user, repo) is not found (404)."""
    pass

class RateLimitError(APIError):
    """Raised when the GitHub rate limit is exceeded (429)."""
    pass