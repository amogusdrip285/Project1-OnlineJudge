"""F12 personal stats."""

from fastapi import APIRouter

from app.deps import AuthUser, DbSession
from app.schemas.users import UserStats
from app.services.user_stats import get_user_stats

router = APIRouter(prefix="/users", tags=["users"])


@router.get("/me/stats")
def my_stats(db: DbSession, user: AuthUser) -> UserStats:
    return get_user_stats(db, user.id)
