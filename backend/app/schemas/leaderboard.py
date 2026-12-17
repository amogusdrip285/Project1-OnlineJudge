"""F1 leaderboard (FEATURES §4 F1)."""

from app.schemas import ApiModel, Page, UtcDatetime


class LeaderboardProblem(ApiModel):
    problem_id: int
    code: str
    max_points: int


class LeaderboardUser(ApiModel):
    id: int
    username: str
    full_name: str


class LeaderboardCell(ApiModel):
    problem_id: int
    score: int
    attempts: int


class LeaderboardRow(ApiModel):
    rank: int
    user: LeaderboardUser
    total_score: int
    solved_count: int
    last_improvement_at: UtcDatetime | None  # null when the user has 0 points
    cells: list[LeaderboardCell]  # same order as `problems`


class LeaderboardPage(Page[LeaderboardRow]):
    problems: list[LeaderboardProblem]
