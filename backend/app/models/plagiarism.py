"""F11 plagiarism reports. The backend inserts PENDING jobs; the judge owns status changes
and writes every pair (FEATURES §3 column ownership)."""

from datetime import datetime

from sqlalchemy import REAL, BigInteger, CheckConstraint, DateTime, ForeignKey, Index, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.constants import PLAGIARISM_STATUSES, sql_in
from app.models.base import Base, created_at_column


class PlagiarismJob(Base):
    __tablename__ = "plagiarism_jobs"
    __table_args__ = (
        CheckConstraint(sql_in("status", PLAGIARISM_STATUSES), name="status"),
        Index("ix_plagiarism_jobs_contest_problem", "contest_id", "problem_id"),
    )

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    contest_id: Mapped[int] = mapped_column(
        BigInteger, ForeignKey("contests.id", ondelete="CASCADE")
    )
    problem_id: Mapped[int] = mapped_column(
        BigInteger, ForeignKey("problems.id", ondelete="CASCADE")
    )
    status: Mapped[str] = mapped_column(Text, server_default="PENDING")
    error: Mapped[str | None] = mapped_column(Text)
    created_at: Mapped[datetime] = created_at_column()
    started_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    finished_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))


class PlagiarismPair(Base):
    __tablename__ = "plagiarism_pairs"
    __table_args__ = (CheckConstraint("similarity BETWEEN 0 AND 1", name="similarity_range"),)

    job_id: Mapped[int] = mapped_column(
        BigInteger, ForeignKey("plagiarism_jobs.id", ondelete="CASCADE"), primary_key=True
    )
    submission_a: Mapped[int] = mapped_column(
        BigInteger, ForeignKey("submissions.id"), primary_key=True
    )
    submission_b: Mapped[int] = mapped_column(
        BigInteger, ForeignKey("submissions.id"), primary_key=True
    )
    similarity: Mapped[float] = mapped_column(REAL)
