# Debian Bookworm ships OpenJDK 17 (openjdk-17-jdk-headless) alongside gcc/g++.
FROM python:3.12-slim-bookworm AS base

RUN apt-get update \
    && apt-get install -y --no-install-recommends ca-certificates gcc g++ openjdk-17-jdk-headless \
    && rm -rf /var/lib/apt/lists/*

# F9: install testlib.h into /usr/local/include so custom checkers can `#include "testlib.h"`.
RUN python3 -c "\
import os, urllib.request; \
url = 'https://raw.githubusercontent.com/MikeMirzayanov/testlib/master/testlib.h'; \
data = urllib.request.urlopen(url, timeout=30).read(); \
assert b'registerTestlibCmd' in data, 'unexpected testlib.h content'; \
path = '/usr/local/include/testlib.h'; \
open(path, 'wb').write(data); \
os.chmod(path, 0o644)"

COPY --from=ghcr.io/astral-sh/uv:0.11 /uv /usr/local/bin/uv

# The venv is only for the worker itself. Submissions run with PATH=/usr/local/bin:/usr/bin:/bin
# (judge/sandbox.py), so user code gets the plain system python3 without psycopg etc.
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    UV_COMPILE_BYTECODE=1 \
    UV_LINK_MODE=copy \
    UV_PYTHON_DOWNLOADS=never \
    UV_PROJECT_ENVIRONMENT=/opt/venv \
    PATH="/opt/venv/bin:$PATH"

WORKDIR /app
COPY pyproject.toml uv.lock .python-version ./
RUN uv sync --frozen --no-dev --no-install-project

# --- Test image: `docker build --target test -t oj-judge-test judge && docker run --rm oj-judge-test`
FROM base AS test
RUN uv sync --frozen --no-install-project
COPY . .
CMD ["python", "-m", "pytest", "-v"]

# --- Runtime image (default target, used by docker compose) ---
FROM base AS runtime
COPY . .
# Runs as root ON PURPOSE: the worker drops each submission's process to an unprivileged uid
# (unique per worker in 20000..59999, see judge/sandbox.py). No internet (`internal` network).
CMD ["python", "main.py"]
