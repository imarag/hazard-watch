from uuid import UUID

from pydantic import BaseModel, EmailStr

from src.users import UserPublic


class TokenPayload(BaseModel):
    sub: UUID
    iat: int
    exp: int


class LoginRequest(BaseModel):
    email: EmailStr
    password: str


class LoginResponse(BaseModel):
    user: UserPublic
    token: str
