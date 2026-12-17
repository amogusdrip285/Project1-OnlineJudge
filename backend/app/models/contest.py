from datetime import datetime

from sqlalchemy import (
    BigInteger,
    Boolean,
    CheckConstraint,
    DateTime,
    ForeignKey,
    Index,
    Integer,
    Text,
)
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.sql import expression

from app.models.base import Base, created_at_column


class Contest(Base):
    __tablename__ = "contests"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    code: Mapped[str] = mapped_column(Text, unique=True)
    title: Mapped[str] = mapped_column(Text)
    description: Mapped[str] = mapped_column(Text, server_default="")
    start_time: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    end_time: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    is_public: Mapped[bool] = mapped_column(Boolean, server_default=expression.true())
    show_leaderboard: Mapped[bool] = mapped_column(  # F1
        Boolean, server_default=expression.true()
    )
    created_at: Mapped[datetime] = created_at_column()


class ContestProblem(Base):
    __tablename__ = "contest_problems"
    __table_args__ = (CheckConstraint("max_points > 0", name="max_points_positive"),)

    contest_id: Mapped[int] = mapped_column(
        BigInteger, ForeignKey("contests.id", ondelete="CASCADE"), primary_key=True
    )
    problem_id: Mapped[int] = mapped_column(
        BigInteger, ForeignKey("problems.id", ondelete="CASCADE"), primary_key=True
    )
    max_points: Mapped[int] = mapped_column(Integer)
    order_index: Mapped[int] = mapped_column(Integer)


class ContestParticipant(Base):
    """F6: who may see a private contest (`is_public = false`)."""

    __tablename__ = "contest_participants"

    contest_id: Mapped[int] = mapped_column(
        BigInteger, ForeignKey("contests.id", ondelete="CASCADE"), primary_key=True
    )
    user_id: Mapped[int] = mapped_column(
        BigInteger, ForeignKey("users.id", ondelete="CASCADE"), primary_key=True
    )


class Announcement(Base):
    """F13: a note the teacher posts during a contest."""

    __tablename__ = "announcements"
    __table_args__ = (Index("ix_announcements_contest_id", "contest_id"),)

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    contest_id: Mapped[int] = mapped_column(
        BigInteger, ForeignKey("contests.id", ondelete="CASCADE")
    )
    title: Mapped[str] = mapped_column(Text)
    body_md: Mapped[str] = mapped_column(Text)
    created_at: Mapped[datetime] = created_at_column()
