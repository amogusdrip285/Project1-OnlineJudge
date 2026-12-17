from typing import Literal

from app.schemas import ApiModel, UtcDatetime

ContestStatus = Literal["upcoming", "running", "ended"]


class ContestListItem(ApiModel):
    id: int
    code: str
    title: str
    start_time: UtcDatetime | None
    end_time: UtcDatetime | None
    problem_count: int
    status: ContestStatus  # F3
    server_time: UtcDatetime  # F3: the countdown uses this, not the browser clock


class ContestDetail(ApiModel):
    id: int
    code: str
    title: str
    description: str
    start_time: UtcDatetime | None
    end_time: UtcDatetime | None
    status: ContestStatus
    server_time: UtcDatetime
    show_leaderboard: bool  # F1: the frontend hides the tab when false
