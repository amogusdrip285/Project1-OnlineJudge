"""F4 more languages: allow c11 and java17 in submissions and test_runs.

Revision ID: f04
Revises: f02
Create Date: 2026-12-17
"""

from collections.abc import Sequence

from alembic import op

revision: str = "f04"
down_revision: str | None = "f02"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None

OLD = "language IN ('cpp17','python3')"
NEW = "language IN ('cpp17','python3','c11','java17')"
TABLES = ("submissions", "test_runs")


def _replace_check(expression: str) -> None:
    for table in TABLES:
        op.drop_constraint(op.f(f"ck_{table}_language"), table, type_="check")
        op.create_check_constraint("language", table, expression)


def upgrade() -> None:
    _replace_check(NEW)


def downgrade() -> None:
    # Fails if rows in the new languages exist: delete them first on purpose.
    _replace_check(OLD)
