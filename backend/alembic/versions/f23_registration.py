"""F23: email of accounts that people create themselves; one account per mailbox.

Accounts made by a teacher have no email.

Revision ID: f23
Revises: f21
Create Date: 2026-12-31
"""

from collections.abc import Sequence

import sqlalchemy as sa
from alembic import op

revision: str = "f23"
down_revision: str | None = "f21"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    op.add_column("users", sa.Column("email", sa.Text(), nullable=True))
    op.add_column("users", sa.Column("email_key", sa.Text(), nullable=True))
    op.create_unique_constraint(op.f("uq_users_email_key"), "users", ["email_key"])


def downgrade() -> None:
    op.drop_constraint(op.f("uq_users_email_key"), "users", type_="unique")
    op.drop_column("users", "email_key")
    op.drop_column("users", "email")
