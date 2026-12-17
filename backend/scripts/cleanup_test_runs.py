"""Delete test runs older than 24 h (FEATURES F2). Run on backend start by entrypoint.sh.

uv run python -m scripts.cleanup_test_runs
"""

import logging

from app.db import SessionLocal
from app.services.runs import delete_old_runs

logger = logging.getLogger(__name__)


def main() -> None:
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(name)s %(message)s")
    with SessionLocal() as db:
        logger.info("Deleted %d old test runs", delete_old_runs(db))


if __name__ == "__main__":
    main()
