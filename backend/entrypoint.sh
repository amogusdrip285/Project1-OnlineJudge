#!/bin/sh
# Apply DB migrations, then start the API. The judge waits for this container to be healthy.
set -e
# Testcase files are read only by the backend (owner) and the judge (root). umask 027 keeps every
# new file unreadable for the uid 10002 that runs submissions in the judge, so user code cannot
# read the expected outputs; chmod fixes files written before this rule existed.
umask 027
chmod -R o-rwx "${PROBLEMS_DIR:-/data/problems}" 2>/dev/null || true
alembic upgrade head
# F2: test runs are throwaway; drop those older than 24 h.
python -m scripts.cleanup_test_runs
if [ "${SEED_ON_START:-false}" = "true" ]; then
  python -m scripts.seed
  python -m scripts.load_library
fi
exec uvicorn app.main:app --host 0.0.0.0 --port 8000
