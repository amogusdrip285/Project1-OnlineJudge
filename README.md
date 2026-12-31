# Online Judge

A small online judge for a school project: contests, problems, code submissions, automatic
judging with partial scores.

## Run it

Needs Docker Desktop (Windows: WSL 2 backend).

```bash
cp .env.example .env
docker compose up --build
```

| What | URL |
|---|---|
| Frontend | http://localhost:5173 |
| API health | http://localhost:8000/api/health |
| API docs (Swagger) | http://localhost:8000/docs |
| Postgres | `127.0.0.1:5432` (not `localhost`: on Windows it tries IPv6 first and hangs), user/db `oj`, password in `.env` |

Stop with `Ctrl+C`; wipe the database **and** the testcase volume with `docker compose down -v`.

### Demo data

With `SEED_ON_START=true` (the default in `.env.example`) the backend loads demo data on every
start; it is safe to run again and never deletes submissions.

| Username | Password | Role |
|---|---|---|
| `admin` | `admin123` | admin |
| `student1` | `123456` | student — no submissions |
| `student2` | `123456` | student — has an AC, a PARTIAL (70/100) and a CE submission |
| `student3` | `123456` | student |

Anyone else can create a student account at `/register` with an email address (one account per
email; nothing is sent to it). Admin accounts are made with `scripts.create_admin`.

Contest `project120261` has the 5 problems in [data/seed/problems/](data/seed/problems/) (560
points in total). Each problem folder has `problem.yaml`, `statement.md`, `statement.vi.md`,
`tests/` and reference `solutions/`.

### Roadmap and problem library

[data/library/](data/library/) holds 531 problems and `roadmap.yaml`, which puts them in
order: 7 levels, 63 topics. The demo data includes it. Load it by hand (a real class, or after
editing the roadmap) with:

```bash
docker compose exec backend python -m scripts.load_library
```

It adds only what is missing. Problems that exist already keep your edits; the roadmap itself is
replaced by the file.

To add a problem, create `data/library/problems/<CODE>/`:

| File | What |
|---|---|
| `problem.yaml` | code, titles (`title`, `title_vi`), level, limits, tags, number of samples |
| `statement.md`, `statement.vi.md` | the statement in English and Vietnamese |
| `solutions/` | `ac.cpp`; `ac.py` or a simple slow `brute.py`; wrong solutions as `wa.*` |
| `tests.zip` | written by the generator below |

Then describe its inputs in the file of its level in `data/library/inputs/`, add the code to a topic
in `roadmap.yaml` and run `python data/library/generate.py <CODE>` (needs g++ and Python). It writes
a test only if the two solutions agree. The judge tests run every solution against its limits.

### Without the real judge

`scripts/fake_judge.py` marks every PENDING submission as AC. Use it only while the judge
container is stopped:

```bash
docker compose stop judge
docker compose exec backend python -m scripts.fake_judge
```

### Smoke test

From the repo root, with the stack running (and a judge or the fake judge):

```bash
python scripts/smoke_test.py   # login -> submit A+B -> AC -> points updated
```

## Project layout

| Folder | Owner | What |
|---|---|---|
| `backend/` | A | FastAPI REST API, DB models, Alembic migrations |
| `judge/` | B | Judge worker (`cpp17`, `python3`, `c11`, `java17`; submissions, custom runs, checkers, plagiarism) |
| `frontend/` | C | React app for students and teachers (English and Vietnamese) |
| `data/seed/problems/` | all | Sample problems + testcases committed to git |
| `data/library/` | all | Roadmap and its problems, with tests and solutions |
| `docs/` | all | Plans and specs — start with [docs/MASTER_PLAN.md](docs/MASTER_PLAN.md) |

## Backend development

```bash
cd backend
uv sync                      # install deps into backend/.venv
uv run pytest                # tests (DB tests skip unless TEST_DATABASE_URL is set)
uv run ruff check . && uv run ruff format .
```

DB tests against the compose database:

```bash
docker compose up -d db
docker compose exec db createdb -U oj oj_test
TEST_DATABASE_URL=postgresql://oj:change-me@127.0.0.1:5432/oj_test uv run pytest
```

New migration (after changing `app/models/`):

```bash
uv run alembic revision -m "f01 leaderboard"   # then write upgrade()/downgrade()
```

## Judge development

```bash
cd judge
uv sync                      # install deps into judge/.venv
uv run ruff check . && uv run ruff format .
uv run pytest                # pure unit tests (Linux/DB tests skip automatically on Windows)
```

Full test suite (sandbox rlimits, uid drop, verdict samples, seed solutions) inside Docker (Linux):

```bash
docker build --target test -t oj-judge-test judge
docker run --rm -v "$PWD/data/seed:/data/seed:ro" -v "$PWD/data/library:/data/library:ro" oj-judge-test
```

DB tests (requires a disposable Postgres DB with backend migrations applied):

```bash
cd backend && DATABASE_URL=postgresql://oj:change-me@127.0.0.1:5432/oj_judge_test uv run alembic upgrade head
cd ../judge && TEST_DATABASE_URL=postgresql://oj:change-me@127.0.0.1:5432/oj_judge_test uv run pytest tests/test_db.py
```

Scale to multiple judge workers (F16; safe via `FOR UPDATE SKIP LOCKED`) and run the end-to-end
security, feature & 30-submission load verification:

```bash
docker compose up -d --build --wait --scale judge=3
python scripts/smoke_test.py
python judge/scripts/verify_stack.py
```

## Frontend development

Needs Node 24. Details: [frontend/README.md](frontend/README.md).

```bash
cd frontend
npm ci
npm run dev                  # mock data, no backend needed: student1 / 123456
VITE_USE_MOCKS=false npm run dev   # against the API on :8000
npm run lint && npm test && npm run build
npm run e2e                  # browser tests; needs the whole stack with demo data
```

## Use it for a real class

`docker-compose.prod.yml` serves the built app with nginx on port 80 and hides the API behind it
(Docker Compose 2.24 or newer).

1. In `.env` set `ENV=production`, `SEED_ON_START=false`, a random `JWT_SECRET`
   (`openssl rand -hex 32`) and a new `POSTGRES_PASSWORD` (also inside `DATABASE_URL`).
2. Start it:
   ```bash
   docker compose -f docker-compose.yml -f docker-compose.prod.yml up -d --build
   ```
3. Create the first admin (it asks for a password):
   ```bash
   docker compose exec backend python -m scripts.create_admin teacher1 --name "Nguyen Van A"
   ```
4. Load the roadmap and its problems (optional; it adds no accounts and no contests):
   ```bash
   docker compose exec backend python -m scripts.load_library
   ```
5. Sign in, write a problem, create a contest and import the class from a CSV file.

If a student forgets their password: `... python -m scripts.create_admin <username> --reset`.

Two things are up to you: put an HTTPS proxy in front when the site is reachable from the
internet (passwords travel in plain text over HTTP), and back up the `pgdata` and `problems`
volumes.

## Workflow

Branch per feature (`backend/auth`, `judge/limits`, `frontend/problem-page`), open a PR, merge
yourself when CI is green, and post the link in the group chat. Details:
[docs/MASTER_PLAN.md §10](docs/MASTER_PLAN.md).

## Docs

- [docs/PLAN.md](docs/PLAN.md) — MVP scope and work split
- [docs/MASTER_PLAN.md](docs/MASTER_PLAN.md) — DB, API and judge specs, conventions, schedule
- [docs/FEATURES.md](docs/FEATURES.md) — features for weeks 4–6
- [docs/PERSON_A.md](docs/PERSON_A.md) — backend plan
- [docs/WEEK2_PLAN.md](docs/WEEK2_PLAN.md) — week 2 (walking skeleton) plan for A, B, C
- [docs/reports/](docs/reports/) — weekly progress reports
