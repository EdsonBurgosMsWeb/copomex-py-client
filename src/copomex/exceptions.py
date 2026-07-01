class CopomexError(Exception):
    """Base exception for copomex-py-client."""


class CopomexAPIError(CopomexError):
    """Raised when the API returns error=true."""

    def __init__(self, code: int, message: str) -> None:
        self.code = code
        self.message = message
        super().__init__(f"[{code}] {message}")


class CopomexHTTPError(CopomexError):
    """Raised on non-2xx HTTP responses."""

    def __init__(self, status_code: int) -> None:
        self.status_code = status_code
        super().__init__(f"HTTP {status_code}")
