"""Allowed enum values (MASTER_PLAN §4.2, §7.2). Stored as TEXT + CHECK constraints."""

ROLES = ("student", "admin")
LEVELS = ("easy", "medium", "hard")
LANGUAGES = ("cpp17", "python3", "c11", "java17")  # F4 adds c11, java17
SUBMISSION_STATUSES = ("PENDING", "JUDGING", "AC", "WA", "TLE", "MLE", "RE", "CE", "PARTIAL", "SE")
TEST_VERDICTS = ("AC", "WA", "TLE", "MLE", "RE")
FINAL_STATUSES = ("AC", "WA", "TLE", "MLE", "RE", "CE", "PARTIAL", "SE")
IN_PROGRESS_STATUSES = ("PENDING", "JUDGING")

# F2 test runs
RUN_STATUSES = ("PENDING", "JUDGING", "DONE", "CE", "SE")
RUN_VERDICTS = ("OK", "TLE", "MLE", "RE")

# F17: built-in contest that holds practice submissions; hidden from contest lists
PRACTICE_CONTEST_CODE = "practice"

# F9 checkers
CHECKER_TYPES = ("exact", "float", "custom")

# F11 plagiarism
PLAGIARISM_STATUSES = ("PENDING", "RUNNING", "DONE", "FAILED")


def sql_in(column: str, values: tuple[str, ...]) -> str:
    """Build a CHECK expression like "role IN ('student','admin')" from trusted constants."""
    quoted = ",".join(f"'{value}'" for value in values)
    return f"{column} IN ({quoted})"
