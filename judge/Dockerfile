FROM python:3.12-slim

RUN apt-get update \
    && apt-get install -y --no-install-recommends g++ \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app
RUN pip install --no-cache-dir "psycopg[binary]>=3.1" pyyaml
COPY . .

# Runs as root ON PURPOSE: the worker drops each submission's process to uid 10002
# (see judge/sandbox.py). The container has no internet (compose `internal` network).
CMD ["python", "main.py"]
