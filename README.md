# Online Judge

An online judge for a school project, in Vietnamese and English:

- **Students** solve problems in contests or follow a roadmap of 531 practice problems from first
  programs to expert topics, in C++, C, Java or Python. They can try code on their own input first.
- **Every submission is judged automatically**, with partial scores and results per test. There are
  leaderboards, a submission history and a results page for each problem.
- **Teachers** create problems and contests, import a class from a CSV file, export scores to Excel,
  rejudge, post announcements and check for copied code.

The site opens in Vietnamese; the language and the light or dark theme can be switched in the header.

## Run it

Needs only Docker: Docker Desktop on Windows (WSL 2 backend) and macOS, or Docker Engine with the
Compose plugin on Linux.

```bash
cp .env.example .env
docker compose up --build
```

| What | URL |
|---|---|
| The site | http://localhost:5173 |
| API health | http://localhost:8000/api/health |
| API docs (Swagger) | http://localhost:8000/docs |
| Postgres | `127.0.0.1:5432` (not `localhost`: on Windows it tries IPv6 first and hangs), user/db `oj`, password in `.env` |

The first start takes a while: it builds the images and loads 531 problems. Stop with `Ctrl+C`; wipe the database **and** the testcase volume with `docker compose down -v`.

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
email; nothing is sent to it). More admins:
`docker compose exec backend python -m scripts.create_admin <username> --name "<full name>"`.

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
in `roadmap.yaml` and run `python3 data/library/generate.py <CODE>` (needs g++ and Python). It writes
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
python3 scripts/smoke_test.py  # login -> submit A+B -> AC -> points updated
```

## Project layout

A, B and C are the three team members (backend, judge, frontend).

| Folder | Owner | What |
|---|---|---|
| `backend/` | A | FastAPI REST API, DB models, Alembic migrations |
| `judge/` | B | Judge worker (`cpp17`, `python3`, `c11`, `java17`; submissions, custom runs, checkers, plagiarism) |
| `frontend/` | C | React app for students and teachers (English and Vietnamese) |
| `data/seed/problems/` | all | Sample problems + testcases committed to git |
| `data/library/` | all | Roadmap and its problems, with tests and solutions |
| `scripts/` | A | Smoke test of the running stack |
| `.github/` | all | CI workflow and pull request template |
| `docs/` | all | Plans and specs — start with [docs/MASTER_PLAN.md](docs/MASTER_PLAN.md) |

## Backend development

Needs [uv](https://docs.astral.sh/uv/), which also installs Python 3.12 or newer.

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
uv run pytest                # tests that need Linux, a compiler or a database are skipped without it
```

Full test suite (sandbox rlimits, uid drop, verdict samples, seed solutions) inside Docker (Linux):

```bash
docker build --target test -t oj-judge-test judge
docker run --rm -v "$PWD/data/seed:/data/seed:ro" -v "$PWD/data/library:/data/library:ro" oj-judge-test
```

DB tests, in a database of their own (they empty its tables) with the backend's migrations:

```bash
docker compose up -d db
docker compose exec db createdb -U oj oj_judge_test
cd backend && DATABASE_URL=postgresql://oj:change-me@127.0.0.1:5432/oj_judge_test uv run alembic upgrade head
cd ../judge && TEST_DATABASE_URL=postgresql://oj:change-me@127.0.0.1:5432/oj_judge_test uv run pytest tests/test_db.py
```

Scale to multiple judge workers (F16; safe via `FOR UPDATE SKIP LOCKED`) and run the end-to-end
security, feature & 30-submission load verification:

```bash
docker compose up -d --build --wait --scale judge=3
python3 scripts/smoke_test.py
python3 judge/scripts/verify_stack.py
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
5. Sign in at `http://<server>/`, write a problem, create a contest and import the class from a CSV
   file with the header `username,full_name,password` (UTF-8, passwords of at least 6 characters).

If a student forgets their password: `... python -m scripts.create_admin <username> --reset`.

Know before you open it to the internet:

- **Use HTTPS.** Over plain HTTP passwords can be read on the way. Put an HTTPS proxy or a tunnel
  (for example Cloudflare Tunnel) in front of port 80.
- **Anyone can sign up** at `/register` and sees the public contests, the practice problems and the
  roadmap. For an exam, make the contest private and add its participants.
- **Back up** the volumes `pgdata` (database) and `problems` (testcases). The database alone:
  `docker compose exec -T db pg_dump -U oj oj | gzip > backup.sql.gz`.

## Workflow

Branch per feature (`backend/auth`, `judge/limits`, `frontend/problem-page`), open a PR, merge
yourself when CI is green, and post the link in the group chat. Details:
[docs/MASTER_PLAN.md §10](docs/MASTER_PLAN.md).

## Docs

How it works now:

- [docs/MASTER_PLAN.md](docs/MASTER_PLAN.md) — tables, API and judge rules, conventions, CI
- [docs/FEATURES.md](docs/FEATURES.md) — every feature after the MVP (F1–F23) with its API
- [docs/PERSON_A.md](docs/PERSON_A.md) — backend: layout, security rules, tests
- [frontend/README.md](frontend/README.md) — frontend: layout, commands, rules

Kept as a record:

- [docs/PLAN.md](docs/PLAN.md) — the MVP plan and work split
- [docs/WEEK2_PLAN.md](docs/WEEK2_PLAN.md) — week 2 plan for A, B, C
- [docs/reports/](docs/reports/) — progress reports
