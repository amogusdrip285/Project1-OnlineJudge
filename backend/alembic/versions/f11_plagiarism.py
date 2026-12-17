"""F11 plagiarism: plagiarism_jobs and plagiarism_pairs.

Revision ID: f11
Revises: f10
Create Date: 2026-12-17
"""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

revision: str = "f11"
down_revision: str | None = "f10"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    op.create_table(
        "plagiarism_jobs",
        sa.Column("id", sa.BigInteger(), primary_key=True),
        sa.Column(
            "contest_id",
            sa.BigInteger(),
            sa.ForeignKey("contests.id", ondelete="CASCADE"),
            nullable=False,
        ),
        sa.Column(
            "problem_id",
            sa.BigInteger(),
            sa.ForeignKey("problems.id", ondelete="CASCADE"),
            nullable=False,
        ),
        sa.Column("status", sa.Text(), nullable=False, server_default="PENDING"),
        sa.Column("error", sa.Text(), nullable=True),
        sa.Column(
            "created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False
        ),
        sa.Column("started_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("finished_at", sa.DateTime(timezone=True), nullable=True),
        sa.CheckConstraint("status IN ('PENDING','RUNNING','DONE','FAILED')", name="status"),
    )
    op.create_index(
        "ix_plagiarism_jobs_contest_problem", "plagiarism_jobs", ["contest_id", "problem_id"]
    )
    op.create_table(
        "plagiarism_pairs",
        sa.Column(
            "job_id",
            sa.BigInteger(),
            sa.ForeignKey("plagiarism_jobs.id", ondelete="CASCADE"),
            primary_key=True,
        ),
        sa.Column(
            "submission_a", sa.BigInteger(), sa.ForeignKey("submissions.id"), primary_key=True
        ),
        sa.Column(
            "submission_b", sa.BigInteger(), sa.ForeignKey("submissions.id"), primary_key=True
        ),
        sa.Column("similarity", sa.REAL(), nullable=False),
        sa.CheckConstraint("similarity BETWEEN 0 AND 1", name="similarity_range"),
    )


def downgrade() -> None:
    op.drop_table("plagiarism_pairs")
    op.drop_table("plagiarism_jobs")
