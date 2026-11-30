from uuid import UUID

from pydantic import NaiveDatetime
from sqlmodel import Field

from src.utils.ids import new_id
from src.utils.time import today

from .schemas import UserBase


class User(UserBase, table=True):
    __tablename__ = "users"  # pyright: ignore[reportAssignmentType]

    id: UUID = Field(default_factory=new_id, primary_key=True)
    hashed_password: str
    created_at: NaiveDatetime = Field(default_factory=today)
