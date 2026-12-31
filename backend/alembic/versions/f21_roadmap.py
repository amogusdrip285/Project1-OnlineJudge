"""F21: Vietnamese titles and statements of problems, and the learning roadmap.

Revision ID: f21
Revises: f17
Create Date: 2026-12-31
"""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op
from sqlalchemy.dialects import postgresql

revision: str = "f21"
down_revision: str | None = "f17"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    for name in ("title_vi", "statement_vi_md"):
        op.add_column("problems", sa.Column(name, sa.Text(), server_default="", nullable=False))
    op.create_table(
        "roadmaps",
        sa.Column("code", sa.Text(), nullable=False),
        sa.Column("content", postgresql.JSONB(), nullable=False),
        sa.Column(
            "updated_at",
            sa.DateTime(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.PrimaryKeyConstraint("code", name=op.f("pk_roadmaps")),
    )


def downgrade() -> None:
    op.drop_table("roadmaps")
    op.drop_column("problems", "statement_vi_md")
    op.drop_column("problems", "title_vi")
