from datetime import UTC, datetime, timedelta
from uuid import UUID

import jwt
from argon2 import PasswordHasher
from argon2.exceptions import InvalidHashError, VerifyMismatchError

from src.auth.schemas import TokenPayload

_hasher = PasswordHasher()


def hash_password(password: str) -> str:
    return _hasher.hash(password)


def verify_password(password: str, password_hash: str) -> bool:
    try:
        return _hasher.verify(password_hash, password)
    except (VerifyMismatchError, InvalidHashError):
        return False


def create_access_token(
    user_id: UUID,
    secret_key: str,
    expires_in: timedelta,
    jwt_algorithm: str = "HS256",
) -> str:
    now = datetime.now(UTC)
    payload = {
        "sub": str(user_id),
        "iat": now,
        "exp": now + expires_in,
    }
    return jwt.encode(payload, secret_key, algorithm=jwt_algorithm)


def decode_access_token(
    token: str, secret_key: str, jwt_algorithm: str = "HS256"
) -> TokenPayload | None:
    try:
        payload = jwt.decode(token, secret_key, algorithms=[jwt_algorithm])
    except jwt.InvalidTokenError:
        return None
    return TokenPayload.model_validate(payload)
