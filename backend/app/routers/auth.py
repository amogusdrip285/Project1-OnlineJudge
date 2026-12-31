from fastapi import APIRouter, Response

from app.deps import AppSettings, AuthUser, DbSession
from app.schemas.auth import LoginRequest, LoginResponse, RegisterRequest, UserOut
from app.schemas.users import ChangePasswordRequest
from app.security import create_access_token
from app.services.auth import authenticate
from app.services.registration import register
from app.services.users import change_password

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/login")
def login(body: LoginRequest, db: DbSession, settings: AppSettings) -> LoginResponse:
    user = authenticate(db, body.username, body.password)
    token = create_access_token(
        user.id, user.role, settings.jwt_secret, settings.jwt_expire_minutes
    )
    return LoginResponse(token=token, user=UserOut.model_validate(user))


@router.post("/register", status_code=201)
def register_account(body: RegisterRequest, db: DbSession, settings: AppSettings) -> LoginResponse:
    """F23. Creates a student account and signs it in."""
    user = register(db, body)
    token = create_access_token(
        user.id, user.role, settings.jwt_secret, settings.jwt_expire_minutes
    )
    return LoginResponse(token=token, user=UserOut.model_validate(user))


@router.get("/me")
def me(user: AuthUser) -> UserOut:
    return UserOut.model_validate(user)


@router.post("/change-password", status_code=204)
def change_my_password(body: ChangePasswordRequest, db: DbSession, user: AuthUser) -> Response:
    """F6. The new password needs at least 6 characters."""
    change_password(db, user, body)
    return Response(status_code=204)
