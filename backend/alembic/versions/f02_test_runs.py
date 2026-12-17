"""F2 run with custom input: the test_runs table.

Revision ID: f02
Revises: f01
Create Date: 2026-12-17
"""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

revision: str = "f02"
down_revision: str | None = "f01"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    op.create_table(
        "test_runs",
        sa.Column("id", sa.BigInteger(), primary_key=True),
        sa.Column("user_id", sa.BigInteger(), sa.ForeignKey("users.id"), nullable=False),
        sa.Column("problem_id", sa.BigInteger(), sa.ForeignKey("problems.id"), nullable=False),
        sa.Column("language", sa.Text(), nullable=False),
        sa.Column("source_code", sa.Text(), nullable=False),
        sa.Column("input", sa.Text(), nullable=False),
        sa.Column("status", sa.Text(), nullable=False, server_default="PENDING"),
        sa.Column("verdict", sa.Text(), nullable=True),
        sa.Column("stdout", sa.Text(), nullable=True),
        sa.Column("stderr", sa.Text(), nullable=True),
        sa.Column("compile_output", sa.Text(), nullable=True),
        sa.Column("time_ms", sa.Integer(), nullable=True),
        sa.Column("memory_kb", sa.Integer(), nullable=True),
        sa.Column(
            "created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False
        ),
        sa.Column("judging_started_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("finished_at", sa.DateTime(timezone=True), nullable=True),
        sa.CheckConstraint("language IN ('cpp17','python3')", name="language"),
        sa.CheckConstraint("status IN ('PENDING','JUDGING','DONE','CE','SE')", name="status"),
        sa.CheckConstraint("verdict IN ('OK','TLE','MLE','RE')", name="verdict"),
    )
    op.create_index(
        "ix_test_runs_pending",
        "test_runs",
        ["id"],
        postgresql_where=sa.text("status = 'PENDING'"),
    )
    op.create_index("ix_test_runs_user_id", "test_runs", ["user_id"])


def downgrade() -> None:
    op.drop_table("test_runs")
