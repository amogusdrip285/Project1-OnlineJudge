"""F21 learning roadmap."""

from fastapi import APIRouter

from app.deps import AuthUser, DbSession
from app.schemas.roadmap import RoadmapOut
from app.services import roadmap

router = APIRouter(prefix="/roadmap", tags=["practice"])


@router.get("")
def get_roadmap(db: DbSession, user: AuthUser) -> RoadmapOut:
    return roadmap.get_roadmap(db, user)
