from fastapi import APIRouter

from src.dependencies import SessionDep
from src.users import UserPublic

from .schemas import LoginRequest, LoginResponse
from .service import authenticate_user, issue_token

router = APIRouter(tags=["auth"])


@router.post("/login")
def login(login_params: LoginRequest, session: SessionDep) -> LoginResponse:
    user = authenticate_user(session, login_params.email, login_params.password)
    return LoginResponse(
        user=UserPublic.model_validate(user, from_attributes=True),
        token=issue_token(user.id),
    )
