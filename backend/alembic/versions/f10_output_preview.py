"""F10 sample output preview: submission_results.output_preview.

Revision ID: f10
Revises: f09
Create Date: 2026-12-17
"""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

revision: str = "f10"
down_revision: str | None = "f09"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    op.add_column("submission_results", sa.Column("output_preview", sa.Text(), nullable=True))


def downgrade() -> None:
    op.drop_column("submission_results", "output_preview")
