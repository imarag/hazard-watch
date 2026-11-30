from datetime import timedelta
from uuid import UUID

from fastapi import HTTPException
from sqlmodel import Session

from src.core.settings import settings
from src.users import User, find_user_by_email

from .utils import create_access_token, verify_password


def issue_token(user_id: UUID) -> str:
    return create_access_token(
        user_id,
        settings.jwt_secret_key,
        timedelta(minutes=settings.access_token_expire_hours),
        settings.jwt_algorithm,
    )


def authenticate_user(session: Session, email: str, password: str) -> User:
    user = find_user_by_email(session, email)

    if user is None or not verify_password(password, user.hashed_password):
        raise HTTPException(status_code=401, detail="Invalid email or password.")

    return user
