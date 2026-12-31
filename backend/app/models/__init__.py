"""Import every model here so `Base.metadata` knows all tables (used by Alembic)."""

from app.models.base import Base
from app.models.contest import Announcement, Contest, ContestParticipant, ContestProblem
from app.models.plagiarism import PlagiarismJob, PlagiarismPair
from app.models.problem import Problem, Testcase
from app.models.roadmap import Roadmap
from app.models.submission import Submission, SubmissionResult, TestRun
from app.models.user import User

__all__ = [
    "Announcement",
    "Base",
    "Contest",
    "ContestParticipant",
    "ContestProblem",
    "PlagiarismJob",
    "PlagiarismPair",
    "Problem",
    "Roadmap",
    "Submission",
    "SubmissionResult",
    "TestRun",
    "Testcase",
    "User",
]
