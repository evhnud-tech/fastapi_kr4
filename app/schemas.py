from __future__ import annotations

from typing import Optional

from pydantic import BaseModel, EmailStr, conint, constr


class ErrorDetail(BaseModel):
    code: int
    message: str


class ValidationErrorResponse(BaseModel):
    detail: str
    errors: list[dict]


class CustomErrorResponse(BaseModel):
    error: ErrorDetail


class UserIn(BaseModel):
    username: str
    age: int


class UserOut(UserIn):
    id: int


class ValidationUser(BaseModel):
    username: str
    age: conint(gt=18)
    email: EmailStr
    password: constr(min_length=8, max_length=16)
    phone: Optional[str] = "Unknown"


class ValidationUserResponse(BaseModel):
    message: str
    user: ValidationUser
