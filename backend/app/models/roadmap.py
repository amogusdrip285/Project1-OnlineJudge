from datetime import datetime

from sqlalchemy import DateTime, Text, func
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column

from app.models.base import Base


class Roadmap(Base):
    """F21: the learning roadmap, as loaded from `data/library/roadmap.yaml`.

    One document (see `schemas.roadmap.RoadmapContent`): it is always read and replaced whole, and
    it names problems by code, so a problem can be missing or leave practice without breaking it.
    """

    __tablename__ = "roadmaps"

    code: Mapped[str] = mapped_column(Text, primary_key=True)
    content: Mapped[dict] = mapped_column(JSONB)
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), onupdate=func.now()
    )
