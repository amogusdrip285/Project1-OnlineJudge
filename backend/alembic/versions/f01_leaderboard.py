"""F1 leaderboard: contests.show_leaderboard, and an index for per-contest queries.

Revision ID: f01
Revises: 0001
Create Date: 2026-12-17
"""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

revision: str = "f01"
down_revision: str | None = "0001"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    op.add_column(
        "contests",
        sa.Column("show_leaderboard", sa.Boolean(), nullable=False, server_default=sa.true()),
    )
    # Leaderboard, CSV export, stats and rejudge all scan one contest's submissions.
    op.create_index("ix_submissions_contest_problem", "submissions", ["contest_id", "problem_id"])


def downgrade() -> None:
    op.drop_index("ix_submissions_contest_problem", table_name="submissions")
    op.drop_column("contests", "show_leaderboard")
