from __future__ import annotations


class CustomExceptionA(Exception):
    def __init__(self, message: str = "Business rule A was violated", status_code: int = 409) -> None:
        self.message = message
        self.status_code = status_code
        super().__init__(message)


class CustomExceptionB(Exception):
    def __init__(self, message: str = "Requested resource was not found", status_code: int = 404) -> None:
        self.message = message
        self.status_code = status_code
        super().__init__(message)
