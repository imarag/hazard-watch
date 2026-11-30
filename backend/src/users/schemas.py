from typing import Annotated
from uuid import UUID

from pydantic import AfterValidator, EmailStr, NaiveDatetime
from sqlmodel import Field, SQLModel

NormalizedEmail = Annotated[EmailStr, AfterValidator(lambda v: v.strip().lower())]


class UserBase(SQLModel):
    email: EmailStr = Field(max_length=255, unique=True)
    name: str


class UserPublic(UserBase):
    id: UUID
    created_at: NaiveDatetime


class UserCreate(SQLModel):
    email: NormalizedEmail
    name: str
    password: str = Field(min_length=8, max_length=128)
