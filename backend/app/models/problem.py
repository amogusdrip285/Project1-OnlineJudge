from datetime import datetime

from sqlalchemy import (
    BigInteger,
    Boolean,
    CheckConstraint,
    Double,
    ForeignKey,
    Integer,
    Text,
    UniqueConstraint,
)
from sqlalchemy.dialects.postgresql import ARRAY
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.sql import expression, text

from app.constants import CHECKER_TYPES, LEVELS, sql_in
from app.models.base import Base, created_at_column


class Problem(Base):
    __tablename__ = "problems"
    __table_args__ = (
        CheckConstraint(sql_in("level", LEVELS), name="level"),
        CheckConstraint(sql_in("checker_type", CHECKER_TYPES), name="checker_type"),
    )

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    code: Mapped[str] = mapped_column(Text, unique=True)
    title: Mapped[str] = mapped_column(Text)
    statement_md: Mapped[str] = mapped_column(Text)
    # F21: the same in Vietnamese; empty = not translated, the UI then shows the fields above.
    title_vi: Mapped[str] = mapped_column(Text, server_default="")
    statement_vi_md: Mapped[str] = mapped_column(Text, server_default="")
    level: Mapped[str] = mapped_column(Text)
    time_limit_ms: Mapped[int] = mapped_column(Integer, server_default="1000")
    memory_limit_mb: Mapped[int] = mapped_column(Integer, server_default="256")
    # F9: how the judge compares output; a custom checker lives at <id>/checker.cpp.
    checker_type: Mapped[str] = mapped_column(Text, server_default="exact")
    float_epsilon: Mapped[float] = mapped_column(Double, server_default="1e-06")
    # F17 practice mode
    tags: Mapped[list[str]] = mapped_column(ARRAY(Text), server_default=text("'{}'"))
    is_practice: Mapped[bool] = mapped_column(Boolean, server_default=expression.false())
    created_at: Mapped[datetime] = created_at_column()


class Testcase(Base):
    __tablename__ = "testcases"
    __table_args__ = (UniqueConstraint("problem_id", "order_index"),)

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    problem_id: Mapped[int] = mapped_column(
        BigInteger, ForeignKey("problems.id", ondelete="CASCADE")
    )
    order_index: Mapped[int] = mapped_column(Integer)
    input_path: Mapped[str] = mapped_column(Text)  # relative to PROBLEMS_DIR
    output_path: Mapped[str] = mapped_column(Text)  # relative to PROBLEMS_DIR
    is_sample: Mapped[bool] = mapped_column(Boolean, server_default=expression.false())
