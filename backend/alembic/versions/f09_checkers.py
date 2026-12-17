"""F9 checkers: problems.checker_type and problems.float_epsilon.

Revision ID: f09
Revises: f06
Create Date: 2026-12-17
"""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

revision: str = "f09"
down_revision: str | None = "f06"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    op.add_column(
        "problems", sa.Column("checker_type", sa.Text(), nullable=False, server_default="exact")
    )
    op.add_column(
        "problems",
        sa.Column("float_epsilon", sa.Double(), nullable=False, server_default="1e-06"),
    )
    op.create_check_constraint(
        "checker_type", "problems", "checker_type IN ('exact','float','custom')"
    )


def downgrade() -> None:
    op.drop_constraint(op.f("ck_problems_checker_type"), "problems", type_="check")
    op.drop_column("problems", "float_epsilon")
    op.drop_column("problems", "checker_type")
