"""F18: live submission status as Server-Sent Events.

The judge only writes to the database, so the server watches the row. Each check uses its own
short session: an open stream never keeps a database connection.
"""

import asyncio
import json
import time
from collections.abc import AsyncIterator, Callable
from contextlib import AbstractContextManager

from sqlalchemy import select
from sqlalchemy.orm import Session
from starlette.concurrency import run_in_threadpool

from app.constants import FINAL_STATUSES
from app.models import Submission

SessionFactory = Callable[[], AbstractContextManager[Session]]

CHECK_INTERVAL_SECONDS = 0.5
MAX_STREAM_SECONDS = 120  # the client then falls back to polling
KEEPALIVE_SECONDS = 15  # stops proxies from closing a quiet connection


def _read_status(sessions: SessionFactory, submission_id: int) -> str | None:
    with sessions() as db:
        return db.scalar(select(Submission.status).where(Submission.id == submission_id))


async def submission_events(sessions: SessionFactory, submission_id: int) -> AsyncIterator[str]:
    """One `status` event per change; ends after a final status."""
    deadline = time.monotonic() + MAX_STREAM_SECONDS
    last_status: str | None = None
    last_sent = time.monotonic()
    while time.monotonic() < deadline:
        status = await run_in_threadpool(_read_status, sessions, submission_id)
        if status is None:
            return
        if status != last_status:
            data = json.dumps({"id": submission_id, "status": status})
            yield f"event: status\ndata: {data}\n\n"
            last_status, last_sent = status, time.monotonic()
        elif time.monotonic() - last_sent > KEEPALIVE_SECONDS:
            yield ": keep-alive\n\n"
            last_sent = time.monotonic()
        if status in FINAL_STATUSES:
            return
        await asyncio.sleep(CHECK_INTERVAL_SECONDS)
