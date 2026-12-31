# Online Judge — Features after the MVP

The MVP in [PLAN.md](PLAN.md) took weeks 1–3. This file has everything built after that: what each
feature does and its DB and API specs, with the conventions of [MASTER_PLAN.md](MASTER_PLAN.md)
(snake_case, UTC ISO timestamps, error envelope, pagination envelope).

**State (31/12/2026): F1–F18 and F20–F23 are built. F19 is not** (reason at the end of §4b). §3–§5
describe the code as it is now; the priorities in §1 and the schedule in §2 are the original plan.

---

## 1. Overview

**Priority:**
- **P1** — must have, week 4.
- **P2** — should have, week 5.
- **P3** — stretch, week 6 only if the P1 + P2 checklist is green.

| ID | Feature | Why it's useful for a school OJ | Prio | A (backend) | B (judge) | C (frontend) |
|---|---|---|---|---|---|---|
| F1 | Contest leaderboard | Students see their ranking; teachers see the class at a glance | P1 | ● | | ● |
| F2 | Run with custom input | Test code before submitting, no wasted submissions | P1 | ● | ● | ● |
| F3 | Contest start/end time + countdown | Real exams and weekly deadlines | P1 | ● | | ● |
| F4 | More languages: C, Java | Common in HUST courses | P1 | ○ | ● | ○ |
| F5 | Export scores to CSV (Excel) | Teachers need grades in a spreadsheet | P1 | ● | | ● |
| F6 | Import students from CSV + private contests | Create a whole class at once; one contest per class | P1 | ● | | ● |
| F7 | Rejudge | Fix a wrong testcase, then re-score everyone | P1 | ● | | ● |
| F8 | Problem stats (solved / attempted) | Shows which problems are hard | P1 | ● | | ● |
| F9 | Float tolerance + custom checker | Problems with decimals or many correct answers | P2 | ○ | ● | ○ (B helps) |
| F10 | Show output diff on sample tests | Students see *why* they failed, without leaking hidden tests | P2 | ○ | ● | ● (B helps) |
| F11 | Plagiarism report | Teachers catch copied code | P2 | ○ | ● | ● (B helps) |
| F12 | Profile & personal stats | Progress tracking, nice for the demo | P2 | ● | | ● |
| F13 | Contest announcements | Teacher posts corrections/hints during a contest | P2 | ● | | ● |
| F14 | ENG / VI language switch | The screenshot UI has it; Vietnamese users | P2 | | | ● |
| F15 | Code draft autosave + load last submission | No lost code on page refresh | P2 | | | ● |
| F16 | Multiple judge workers | Handles a whole class submitting at the deadline | P2 | | ● | |
| F17 | Practice mode ("Learning") with tags | Problems outside contests, filtered by topic | P3 | ● | | ● |
| F18 | Live status via Server-Sent Events | Faster, nicer than polling | P3 | ● | | ● |
| F19 | Stronger sandbox (`isolate`) — not built | Better security | P3 | | ● | |
| F20 | Dark mode | Polish | P3 | | | ● |
| F21 | Roadmap, problem library, Vietnamese statements | Learn algorithms in order, in both languages | P3 | ● | | ● |
| F22 | Submission history, results of a problem | See your own progress and how others did | P3 | ● | | ● |
| F23 | Sign-up with an email address | People can start without a teacher | P3 | ● | | ● |

● = main work, ○ = small change.

---

## 2. Schedule (6 weeks, as planned)

| Week | Goal | A (Backend) | B (Judge) | C (Frontend) |
|---|---|---|---|---|
| 1 | Skeleton + basics | see PLAN.md | see PLAN.md | see PLAN.md |
| 2 | Walking skeleton | see PLAN.md | see PLAN.md | see PLAN.md |
| 3 | MVP complete | see PLAN.md | see PLAN.md | see PLAN.md |
| 4 | **P1 features** | F3, F1, F6, F5, F7, F8, run endpoints for F2 | F2 run worker, F4 C/Java | F3 countdown, F1 leaderboard, F2 run panel, F6/F5/F7 admin UI, F8 columns |
| 5 | **P2 features** + feature freeze on Friday | F12, F13, small parts of F9/F10/F11 | F9 checkers, F10 diffs, F11 plagiarism, F16 scaling, + their UI pages | F12 profile, F13 announcements, F14 i18n, F15 drafts |
| 6 | Hardening + demo | Bug fixes, tests, demo seed data | Security tests on sandbox, load test (30 submissions at once) | Bug fixes, responsive layout, E2E tests |
| 6 (if green) | P3 stretch | F17, F18 | F19 | F17, F18, F20 |

**Order within week 4:** do F3 first (it changes the contest object everyone uses), then F2
(it touches all three parts and takes the longest to integrate), then the rest.

---

## 3. Database changes (all done by A, as Alembic migrations)

One migration per feature, named `fNN_<name>` (e.g. `f02_test_runs`), in `backend/alembic/versions/`.

```sql
-- F1 leaderboard
ALTER TABLE contests ADD COLUMN show_leaderboard BOOLEAN NOT NULL DEFAULT true;
CREATE INDEX ix_submissions_contest_problem ON submissions (contest_id, problem_id);

-- F2 run with custom input
CREATE TABLE test_runs (
  id                 BIGSERIAL PRIMARY KEY,
  user_id            BIGINT NOT NULL REFERENCES users(id),
  problem_id         BIGINT NOT NULL REFERENCES problems(id),
  language           TEXT   NOT NULL
                     CHECK (language IN ('cpp17','python3','c11','java17')),
  source_code        TEXT   NOT NULL,
  input              TEXT   NOT NULL,
  status             TEXT   NOT NULL DEFAULT 'PENDING'
                     CHECK (status IN ('PENDING','JUDGING','DONE','CE','SE')),
  verdict            TEXT   CHECK (verdict IN ('OK','TLE','MLE','RE')),   -- set when DONE
  stdout             TEXT,                                               -- cut to 64 KB
  stderr             TEXT,                                               -- cut to 8 KB
  compile_output     TEXT,
  time_ms            INT,
  memory_kb          INT,
  created_at         TIMESTAMPTZ NOT NULL DEFAULT now(),
  judging_started_at TIMESTAMPTZ,
  finished_at        TIMESTAMPTZ
);
CREATE INDEX ix_test_runs_pending ON test_runs (id) WHERE status = 'PENDING';
CREATE INDEX ix_test_runs_user_id ON test_runs (user_id);

-- F4 languages: submissions.language IN ('cpp17','python3','c11','java17')

-- F6 private contests
CREATE TABLE contest_participants (
  contest_id BIGINT NOT NULL REFERENCES contests(id) ON DELETE CASCADE,
  user_id    BIGINT NOT NULL REFERENCES users(id)    ON DELETE CASCADE,
  PRIMARY KEY (contest_id, user_id)
);

-- F9 checkers
ALTER TABLE problems ADD COLUMN checker_type  TEXT NOT NULL DEFAULT 'exact'
      CHECK (checker_type IN ('exact','float','custom'));
ALTER TABLE problems ADD COLUMN float_epsilon DOUBLE PRECISION NOT NULL DEFAULT 1e-6;
-- custom checker source lives at /data/problems/<problem_id>/checker.cpp

-- F10 sample output preview
ALTER TABLE submission_results ADD COLUMN output_preview TEXT;   -- only for sample tests, cut to 4 KB

-- F11 plagiarism
CREATE TABLE plagiarism_jobs (
  id          BIGSERIAL PRIMARY KEY,
  contest_id  BIGINT NOT NULL REFERENCES contests(id) ON DELETE CASCADE,
  problem_id  BIGINT NOT NULL REFERENCES problems(id) ON DELETE CASCADE,
  status      TEXT   NOT NULL DEFAULT 'PENDING'
              CHECK (status IN ('PENDING','RUNNING','DONE','FAILED')),
  error       TEXT,
  created_at  TIMESTAMPTZ NOT NULL DEFAULT now(),
  started_at  TIMESTAMPTZ,
  finished_at TIMESTAMPTZ
);
CREATE INDEX ix_plagiarism_jobs_contest_problem ON plagiarism_jobs (contest_id, problem_id);
CREATE TABLE plagiarism_pairs (
  job_id       BIGINT NOT NULL REFERENCES plagiarism_jobs(id) ON DELETE CASCADE,
  submission_a BIGINT NOT NULL REFERENCES submissions(id),
  submission_b BIGINT NOT NULL REFERENCES submissions(id),
  similarity   REAL   NOT NULL CHECK (similarity BETWEEN 0 AND 1),
  PRIMARY KEY (job_id, submission_a, submission_b)
);

-- F13 announcements
CREATE TABLE announcements (
  id         BIGSERIAL PRIMARY KEY,
  contest_id BIGINT NOT NULL REFERENCES contests(id) ON DELETE CASCADE,
  title      TEXT   NOT NULL,
  body_md    TEXT   NOT NULL,
  created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);
CREATE INDEX ix_announcements_contest_id ON announcements (contest_id);

-- F17 practice mode
ALTER TABLE problems ADD COLUMN tags TEXT[] NOT NULL DEFAULT '{}';
ALTER TABLE problems ADD COLUMN is_practice BOOLEAN NOT NULL DEFAULT false;

-- F21 roadmap and Vietnamese texts
ALTER TABLE problems ADD COLUMN title_vi        TEXT NOT NULL DEFAULT '';   -- '' = not translated
ALTER TABLE problems ADD COLUMN statement_vi_md TEXT NOT NULL DEFAULT '';
CREATE TABLE roadmaps (
  code       TEXT PRIMARY KEY,
  content    JSONB       NOT NULL,
  updated_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

-- F23 sign-up
ALTER TABLE users ADD COLUMN email     TEXT;
ALTER TABLE users ADD COLUMN email_key TEXT UNIQUE;
```

### Column ownership additions (extends MASTER_PLAN §4.3)

| Table / column | Written by |
|---|---|
| `test_runs` insert (`status='PENDING'`) | **A** |
| `test_runs` PENDING → JUDGING → final + all result columns | **B** |
| `submission_results.output_preview` | **B** |
| `plagiarism_jobs` insert | **A** |
| `plagiarism_jobs` status/started/finished/error, `plagiarism_pairs` | **B** |
| **Rejudge (F7) — the only exception:** A may reset a *final* submission to `PENDING` (see F7) | **A** |
| `contest_participants`, `announcements`, `roadmaps`, new `problems`/`contests`/`users` columns | **A** |

### Judge job order (B)

Each loop, the judge claims at most one job, in this order:
**`test_runs` → `submissions` → `plagiarism_jobs`**.
Test runs go first because they are quick and a student is waiting at the screen. All three use
the same `FOR UPDATE SKIP LOCKED` pattern and the same stale-job recovery as MASTER_PLAN §7.1.

### Env vars of the features (in `.env.example`)

```dotenv
RUN_COOLDOWN_SECONDS=3          # backend: F2 rate limit
RUN_MAX_INPUT_BYTES=65536       # backend: F2
PLAGIARISM_MIN_SIMILARITY=0.5   # judge: F11, pairs below this are not stored
LIBRARY_DIR=/data/library       # backend: F21, roadmap.yaml and its problems
```

### Error codes of the features (extends MASTER_PLAN §6.1)

| HTTP | `error.code` | When |
|---|---|---|
| 403 | `CONTEST_NOT_STARTED` | F3: student opens problems/submits before `start_time` |
| 403 | `CONTEST_ENDED` | F3: student submits after `end_time` |
| 403 | `LEADERBOARD_HIDDEN` | F1, F22: `show_leaderboard=false` and user is not admin |
| 413 | `INPUT_TOO_LARGE` | F2: run input > `RUN_MAX_INPUT_BYTES` |
| 400 | `EMAIL_INVALID` | F23: not a well-formed email address |
| 409 | `EMAIL_TAKEN` | F23: this mailbox has an account |
| 409 | `USERNAME_TAKEN` | F23: this username exists, whatever the case |

---

## 4. Features in detail

### F1 — Contest leaderboard (P1) · A, C

**Rules**
- For each user and problem: best score (same as "points earned").
- `total_score` = sum of best scores. `solved_count` = problems where score = max points.
- Sort by `total_score` DESC, then `last_improvement_at` ASC (the time of the submission that last
  raised the user's total; earlier is better), then `username`.
- Same total and same time → same rank. Compute on request (fine for a class-sized contest).
- Users with no submissions are not listed.

**API**
`GET /api/contests/{id}/leaderboard?page=1&size=50`
```json
{
  "problems": [ { "problem_id": 11, "code": "P_ADD_SUB_MUL_DIV", "max_points": 100 } ],
  "items": [
    {
      "rank": 1,
      "user": { "id": 2, "username": "student1", "full_name": "Nguyen Van A" },
      "total_score": 5170, "solved_count": 53,
      "last_improvement_at": "2026-11-20T09:40:00Z",
      "cells": [ { "problem_id": 11, "score": 100, "attempts": 2 } ]
    }
  ],
  "page": 1, "size": 50, "total": 120
}
```
`cells` uses the same order as `problems`; problems with no attempts have `score: 0, attempts: 0`.

**Frontend:** third tab "Leaderboard" on the contest page. Highlight the current user's row;
the table refreshes every 30 s.
Cell colors: green = full score, yellow = partial, red = attempted with 0 points, empty = not attempted.

---

### F2 — Run with custom input (P1) · A, B, C

**Rules:** a test run does **not** count as a submission and gives no points. It runs the code
once on the given input with the problem's time/memory limits and returns stdout/stderr. There
is no expected output and no comparison.

**API**
- `POST /api/contests/{cid}/problems/{pid}/run`
  `{ "language": "cpp17", "source_code": "...", "input": "3 5\n" }` → 201 `{ "run_id": 77, "status": "PENDING" }`
  Errors: 413 if input > `RUN_MAX_INPUT_BYTES`, 429 if within `RUN_COOLDOWN_SECONDS`, F3 errors.
- `GET /api/runs/{id}` (owner or admin only):
```json
{
  "id": 77, "status": "DONE", "verdict": "OK",
  "stdout": "8\n-2\n15\n0\n", "stderr": "", "compile_output": null,
  "time_ms": 4, "memory_kb": 3300, "created_at": "2026-11-20T09:41:00Z"
}
```

**Judge (B):** reuse the compile + run-one-test code from submissions. Status `CE` if compile
fails, `SE` on judge errors, else `DONE` with `verdict` OK/TLE/MLE/RE.
**Backend (A):** on startup, delete test runs older than 24 h.
**Frontend (C):** panel under the editor with an "Input" box (pre-filled with the first sample),
a "Run" button, and an "Output" box; says whether the output matches when the input is a sample.
Polls every 1.5 s. Shortcuts: Ctrl+' for Run, Ctrl+Enter for Submit.

---

### F3 — Contest time window + countdown (P1) · A, C

**Rules (students only; admins are never blocked)**

| Contest state | See in list | See problems | Submit / run |
|---|---|---|---|
| `upcoming` (now < start_time) | yes | no → `CONTEST_NOT_STARTED` | no |
| `running` | yes | yes | yes |
| `ended` (now > end_time) | yes | yes | no → `CONTEST_ENDED` |

`start_time` / `end_time` = `null` means no limit on that side.

**API:** every contest object (list + detail) gets two new fields:
`"status": "upcoming" | "running" | "ended"` and `"server_time": "2026-11-20T09:49:00Z"`.

**Frontend:** a status chip in the contest list. On the contest page, a countdown
("Starts in 02:13:45" / "Ends in 00:45:10"), computed from `server_time` so a wrong laptop clock
doesn't matter. Turns red in the last 10 minutes. Submit/Run are disabled when ended.

---

### F4 — C and Java (P1) · B (+ small A, C)

In `judge/languages.yaml`:

```yaml
c11:
  source_file: main.c
  compile: ["gcc", "-O2", "-std=c11", "-pipe", "-o", "main", "main.c", "-lm"]
  run: ["./main"]
  time_multiplier: 1.0
java17:
  source_file: Main.java          # students must name the class Main
  compile: ["javac", "-encoding", "UTF-8", "Main.java"]
  run: ["java", "-XX:-UsePerfData", "-XX:ActiveProcessorCount=2",
        "-Xmx{memory_limit_mb}m", "-Xss64m", "-cp", ".", "Main"]
  time_multiplier: 2.0            # JVM startup is slow
  memory_by_jvm: true             # don't use RLIMIT_AS (breaks the JVM); -Xmx sets the limit
```

- **Every language** gets `time_multiplier` (default 1.0). The effective limit is `time_limit_ms × time_multiplier`.
- `judge/samples/` has C and Java versions of the program for every verdict.
- The starter code for Java shows `public class Main`.

---

### F5 — Export scores to CSV (P1) · A, C

`GET /api/admin/contests/{id}/export.csv` → `Content-Type: text/csv`,
`Content-Disposition: attachment; filename="<contest_code>_scores.csv"`.

```
username,full_name,P_ADD_SUB_MUL_DIV,P_BASIC_QUERIES,...,total,solved
student1,Nguyen Van A,100,100,...,5170,53
```

- Encoding **UTF-8 with BOM** so Excel shows Vietnamese names correctly.
- One row per participant (or per user who submitted, for public contests), sorted by username.
- Cells that Excel would run as a formula (starting with `=`, `+`, `-`, `@`) get a `'` in front.
- Frontend: a button on the admin page of the contest.

---

### F6 — Import students + private contests (P1) · A, C

**Rules**
- `is_public = true` → every logged-in user sees it (MVP behavior).
- `is_public = false` → only users in `contest_participants` (and admins) see it; others get 404.

**API**
- `POST /api/admin/users/import` (multipart): `file` = CSV with header `username,full_name,password`,
  optional field `contest_id` adds all imported users (new and existing) as participants.
```json
{ "created": 38, "existing": 2, "added_to_contest": 40,
  "errors": [ { "line": 7, "reason": "username is empty" } ] }
```
  Validates every row first. If any row has an error, nothing is saved (all or nothing).
- `GET /api/admin/users?search=&page=&size=` → paginated `{id, username, full_name, role, email, created_at}`.
- `POST /api/admin/contests/{id}/participants` `{ "user_ids": [2,3] }` / `DELETE .../participants/{user_id}`.
- `GET /api/admin/contests/{id}/participants?page=&size=`.
- `POST /api/auth/change-password` `{ "old_password": "...", "new_password": "..." }` → 204.
  New password at least 6 characters. Imported students should change their password.

**Frontend:** Admin → Users page (table + "Import CSV" with a result summary showing errors by line),
a Participants tab in contest admin, and a "Change password" form on the profile page.

---

### F7 — Rejudge (P1) · A, C

`POST /api/admin/submissions/{id}/rejudge` → 202
`POST /api/admin/contests/{cid}/problems/{pid}/rejudge` → 202 `{ "count": 87 }`

A does, **in one transaction**: delete the submission's `submission_results`; set
`status='PENDING'`, `score=0`, `tests_passed=0`, `tests_total=0`, `time_ms/memory_kb/compile_output/judging_started_at/judged_at = NULL`.
Skip submissions that are currently `PENDING`/`JUDGING`. The judge needs no changes.

**Frontend:** "Rejudge" button on the submission detail page (admin) and "Rejudge all" on the
problems of the contest's admin page, with a confirm dialog that shows the count.

---

### F8 — Problem stats (P1) · A, C

Add to each item of `GET /api/contests/{id}/problems`:
`"solved_count": 41` (users with full score) and `"attempted_count": 52` (users with ≥ 1 submission).

**Frontend:** a column showing `41 / 52`, sortable by the share who solved it (current page only).

---

### F9 — Float tolerance + custom checker (P2) · B (+ A, C)

| `checker_type` | Compare rule |
|---|---|
| `exact` | MVP rule (MASTER_PLAN §7.3) |
| `float` | Split both outputs into tokens. Same token count. Number tokens match if `abs(a-b) <= eps` or `abs(a-b) <= eps*abs(b)`. Other tokens must match exactly. |
| `custom` | Run the checker: `./checker <input_file> <user_output_file> <expected_output_file>`. Exit code 0 = AC, 1 = WA, 2 = WA (presentation), anything else = `SE`. Compatible with [testlib](https://github.com/MikeMirzayanov/testlib) checkers. |

- `POST /api/admin/problems/{id}/checker` (multipart `file` = `checker.cpp`) saves it to
  `/data/problems/<id>/checker.cpp`. The judge compiles it on first use and caches the binary by
  `(problem_id, file modified time)`. `testlib.h` is in the judge image.
- The checker runs with a 10 s time limit inside the same sandbox as user code.
- Problem create/update accepts `checker_type`, `float_epsilon`. Problem detail returns them.
- **UI:** checker fields and checker upload on the admin page of the problem.

---

### F10 — Output diff on sample tests (P2) · B (+ A, C)

- For tests with `is_sample = true`, the judge saves the first 4 KB of the user's output in
  `submission_results.output_preview`. Hidden tests are never shown.
- `GET /api/submissions/{id}` → each item in `results` gets:
```json
{ "order_index": 1, "verdict": "WA", "time_ms": 3, "memory_kb": 3300,
  "is_sample": true,
  "sample": { "input": "3 5\n", "expected": "8\n-2\n15\n0\n", "output": "8\n2\n15\n0\n" } }
```
  `sample` is `null` for hidden tests.
- **UI:** a side-by-side diff of expected vs output with differing lines highlighted (library `diff`).

---

### F11 — Plagiarism report (P2) · B (+ A, C)

**Method:** for each user, take their **best-scoring** submission (newest on a tie) for the
problem. Compare every pair of users with the same language (`judge/judge/plagiarism.py`):
1. Tokenize; remove comments and whitespace; replace identifiers with `ID` and literals with `LIT`.
2. Fingerprints with *k*-grams + winnowing (the MOSS algorithm).
3. `similarity = |A ∩ B| / min(|A|, |B|)`.

Store pairs with `similarity >= PLAGIARISM_MIN_SIMILARITY`.

**API**
- `POST /api/admin/contests/{cid}/problems/{pid}/plagiarism` → 202 `{ "job_id": 5 }`
- `GET /api/admin/plagiarism/{job_id}`:
```json
{
  "id": 5, "status": "DONE", "error": null, "finished_at": "2026-11-20T10:00:00Z",
  "pairs": [
    { "similarity": 0.93,
      "a": { "submission_id": 120, "username": "student7" },
      "b": { "submission_id": 131, "username": "student12" } }
  ]
}
```
  Pairs sorted by similarity, highest first.

**UI:** a "Check plagiarism" button per problem in the contest's admin page, a results table with
similarity bars, and a side-by-side code view (two read-only Monaco editors) for each pair.
**Wording in the UI:** "high similarity", not "cheating" — a teacher makes the final decision.

---

### F12 — Profile & personal stats (P2) · A, C

`GET /api/users/me/stats`:
```json
{
  "solved_count": 53, "submission_count": 140,
  "by_verdict": { "AC": 80, "WA": 30, "TLE": 10, "RE": 8, "CE": 7, "PARTIAL": 5 },
  "by_language": { "cpp17": 120, "python3": 20 },
  "activity": [ { "date": "2026-11-19", "count": 6 } ]
}
```
`activity` covers the last 90 days, days with 0 submissions left out, dates in **Asia/Ho_Chi_Minh**.

**Frontend:** a profile page with stat tiles, a verdict bar chart, and an activity heatmap
(GitHub-style), plus the "Change password" form from F6.

---

### F13 — Announcements (P2) · A, C

- `GET /api/contests/{id}/announcements` → `[{ id, title, body_md, created_at }]`, newest first.
- `POST /api/admin/contests/{id}/announcements` `{ title, body_md }` → 201.
- `DELETE /api/admin/announcements/{id}` → 204.

**Frontend:** poll every 60 s on the contest page. A new announcement shows a toast and a badge;
there is a list in a side panel. Markdown is rendered with the same safe renderer as statements.

---

### F14 — ENG / VI switch (P2) · C

`react-i18next`, files `frontend/src/i18n/en.json` and `vi.json`. Vietnamese until the visitor chooses
English; the choice is saved in localStorage.
**The API stays English:** verdict codes, levels and error codes are translated in the frontend only
(e.g. `WA` → "Sai kết quả"). Problem titles and statements have their own Vietnamese texts (F21).

---

### F15 — Draft autosave + load last submission (P2) · C

- Save editor content to localStorage every 2 s under key
  `draft:<user_id>:<contest_id>:<problem_id>:<language>`. (The user id was added while building it:
  lab computers are shared, and the next student must not find someone else's code.)
- When the problem page opens, restore the draft for the selected language.
- "Load last submission" button: fetches the latest submission via the existing submissions API.
- No backend change.

---

### F16 — Multiple judge workers (P2) · B

Claiming is already safe for several workers (`SKIP LOCKED`). B checks that
`docker compose up --scale judge=3` works (no fixed container name, temp dirs are unique per job),
and runs a load test: 30 submissions at once, all judged correctly, none judged twice.

---

### P3 — F17 to F23 and hints

- **F17 Practice mode:** problems with `is_practice=true` show up on the page `/practice` with tag and
  level filters. Practice submissions use a built-in hidden contest `code='practice'`, so no schema
  change is needed for submissions.
- **F18 Live status (SSE):** `GET /api/submissions/{id}/events` streams status changes. Polling is
  the fallback.
- **F19 `isolate` sandbox (not built):** run each test with [isolate](https://github.com/ioi/isolate)
  (cgroups-based, used by IOI) instead of plain `setrlimit`.
- **F20 Dark mode:** a theme toggle, saved in localStorage; until then the theme of the device.
- **F21 Roadmap:** levels, groups and topics of practice problems with the student's progress, from
  `data/library/`: 7 levels, 63 topics, 531 problems, all in English and Vietnamese. A topic shows its
  next 4 unsolved problems; when fewer than 3 are left, solved ones fill the list up to 4. Pressing the
  topic or "show more" shows all of them.
- **F22 History and results:** a page with all of the user's submissions, and on each problem a tab
  with who solved it, the fastest solutions, how often each verdict occurred, and for each submission
  the running time and the number of passed tests. Nobody's source code is shown.
- **F23 Sign-up:** a visitor creates a student account with a name, username, email and password.
  One mailbox has one account. No verification mail is sent yet.
- **Hints:** a quote (`> …`) at the very end of a statement is a hint. The problem page keeps it closed
  behind a button. The API returns the statement unchanged.

---

## 4b. API notes

All endpoints are listed in Swagger: `http://localhost:8000/docs`. These are the details that the
sections above leave open:

**Who counts in class results.** Leaderboard (F1), CSV export (F5) and problem stats (F8) leave
out users with role `admin`, so a teacher testing solutions doesn't appear in the class results.
They only count problems still attached to the contest. For a **private** contest they list
exactly the current participants (a removed student drops out; the CSV also lists participants
who never submitted).

**Extra fields (additive, nothing removed)**
- `GET /api/contests/{id}` also returns `show_leaderboard` (C hides the tab when `false`).
- Admin contest object: + `show_leaderboard`. Admin problem object and problem detail:
  + `checker_type`, `float_epsilon`.
- `languages` in problem detail is `["cpp17","python3","c11","java17"]` (F4).

**Extra endpoints (needed by the admin UI)**

| Method & path | Request | Response |
|---|---|---|
| `PATCH /api/admin/contests/{id}` | any of `title, description, start_time, end_time, is_public, show_leaderboard` | 200 contest object |
| `PATCH /api/admin/problems/{id}` | any of `title, title_vi, statement_md, statement_vi_md, level, time_limit_ms, memory_limit_mb, checker_type, float_epsilon, tags, is_practice` | 200 problem object |

Only the fields sent change. `start_time`/`end_time` may be `null` (no limit); other fields may
not. `code` can't be changed. `float_epsilon` is 1e-12 … 1.

**Response bodies the sections above don't spell out**
- F2 `POST .../run`: order of checks is 404 → F3 (403) → language/source (400/413) → input
  size (413 `INPUT_TOO_LARGE`) → cooldown (429). The run cooldown is separate from the submit
  cooldown. `GET /api/runs/{id}` for someone else's run → 404. Runs older than 24 h are deleted
  on backend start.
- F6 `POST /api/admin/users/import`: always 200 for a readable CSV. If any row is bad, nothing
  is saved, `created/existing/added_to_contest` are 0 and `errors` lists every bad line (the
  header is line 1). A file problem (not UTF-8, wrong header, no rows, > 1000 rows) → 400;
  > 1 MB → 413 `FILE_TOO_LARGE`. Usernames: 1–50 chars of `A-Z a-z 0-9 _ . -`. Existing users are
  not changed. `added_to_contest` counts users who were not participants yet. Usernames and
  names are trimmed; passwords are kept exactly as typed.
- F6 `POST /api/admin/contests/{id}/participants` → 200 `{ "added": 2 }` (new participants only);
  an unknown user id → 404. `DELETE .../participants/{user_id}` for a non-participant → 404.
  `GET /api/admin/users` and `.../participants` → page of `{id, username, full_name, role, email, created_at}`,
  sorted by username, default `size` 20. `search` (users only) matches username, full name or email.
- F6 `POST /api/auth/change-password`: wrong old password → **400** (not 401, so the frontend
  doesn't log the user out).
- F7 both rejudge endpoints → 202 `{ "count": n }` (n = submissions reset; PENDING/JUDGING skipped).
- F9 `POST /api/admin/problems/{id}/checker` → 201 `{ "size_bytes": 1234 }`. Max 256 KB, UTF-8,
  CRLF → LF. It only saves the file: then set `checker_type: "custom"` with PATCH. Choosing
  `custom` before the file is uploaded → 400, and `POST /api/admin/problems` accepts only
  `exact`/`float` (the file can't exist before the problem does).
- F11 `POST .../plagiarism` while a job for the same problem is still PENDING/RUNNING returns
  that job's id instead of queuing a second one.
- F10 `sample` is `{input, expected, output}`; each part is cut to 4 KB and is `null` if the file
  can't be read or the judge stored no `output_preview`.
- F12 `solved_count` = distinct problems with an `AC` submission (all contests); `by_verdict`
  counts judged submissions only.
- F13 `GET /api/contests/{id}/announcements` is a plain list (not paginated); the contest must be
  visible to the user. `POST` → 201 `{id, title, body_md, created_at}`; title 1–200 chars.

**F17 practice**
- `GET /api/practice/problems?tag=&level=&search=&page=1&size=20` → page envelope + `tags` (all
  practice tags, sorted). Item: `{id, contest_id, code, title, title_vi, level, tags, max_points,
  points_earned, is_complete, solved_count, attempted_count}`.
- `contest_id` is the hidden contest with code `practice`. Opening, running and submitting use the
  ordinary contest endpoints with that id; every practice problem is worth 100 points. The hidden
  contest is not in contest lists, and its code is reserved (creating it → 409).
- Admin problem object, create and `PATCH`: + `tags` (max 10, each max 30 chars, stored in lower
  case) and `is_practice`. Setting `is_practice` attaches the problem to the hidden contest.

**F21 roadmap and Vietnamese texts**
- `GET /api/roadmap` → `{contest_id, levels: [{position, title, title_vi, description,
  description_vi, groups: [{title, title_vi, topics: [{slug, title, title_vi, description,
  description_vi, problems: [{id, code, title, title_vi, level, max_points, points_earned,
  is_complete}]}]}]}]}`. `contest_id` is the hidden practice contest. Problems that are not in
  practice are left out, and so are topics, groups and levels without problems.
- The structure is one JSON document in table `roadmaps`, replaced by `scripts/load_library.py` from
  `data/library/roadmap.yaml`.
- `problems` has `title_vi` and `statement_vi_md` (`''` = not translated; the UI then shows the
  main text). `title_vi` is in every response with a problem's `title`, `problem_title_vi` in
  submissions, `statement_vi_md` in the problem detail and the admin problem object. Create and
  `PATCH` accept both, and `search` also matches `title_vi`.

**F22 history and results**
- `GET /api/submissions?status=&language=&search=&page=&size=` → page of the user's own submissions in
  practice and in contests, newest first, with problem, contest, verdict, passed tests, time and memory.
- `GET /api/contests/{c}/problems/{p}/stats` → number of users who solved and tried the problem, number
  of submissions, counts per verdict and the five
  fastest accepted solutions, at most one per user.
- `GET /api/contests/{c}/problems/{p}/submissions?status=&page=&size=` → page of everyone's submissions.
  `can_open` says whether the user may open the detail page (own submission, or role `admin`).
- Practice results are always visible and count every account. In a real contest the two endpoints
  follow the leaderboard: they leave out admins and answer 403 `LEADERBOARD_HIDDEN` when it is hidden,
  and 403 before the contest starts.

**F23 sign-up**
- `POST /api/auth/register` `{username, full_name, email, password}` → 201 `{token, user}` (same shape
  as login; the role is always `student`). Usernames: 3–50 chars of `A-Z a-z 0-9 _ . -`, unique
  whatever the case. 400 `EMAIL_INVALID`, 409 `EMAIL_TAKEN`, 409 `USERNAME_TAKEN`.
- `users.email` is the address as typed; `users.email_key` (unique) is the same for every spelling of
  one mailbox: lower case, no `+tag`, and no dots for Gmail. Both are null for imported accounts.
- F6 import: a username that someone registered themselves is a row error, not `existing`, so a
  stranger who took a student's username does not get into a private contest.
- Only admins see emails (`email` in `GET /api/admin/users` and in the participants of a contest).

**F18 live status**
- `GET /api/submissions/{id}/events` (Bearer token, owner or admin) → `text/event-stream` with
  `event: status`, `data: {"id": 1, "status": "JUDGING"}` for each change. It ends after the final
  status or after 120 s. `EventSource` can't send the token, so the frontend reads it with `fetch`;
  when it breaks, the page polls `GET /api/submissions/{id}` every 1.5 s.

**Reading for the admin UI** (role `admin`)

| Method & path | Response |
|---|---|
| `GET /api/admin/problems?search=&page=&size=` | page of `{id, code, title, title_vi, level, is_practice, tags, testcase_count, contest_count}` |
| `GET /api/admin/problems/{id}` | problem object |
| `GET /api/admin/contests/{id}` | contest object |
| `GET /api/admin/contests/{id}/problems` | list of `{problem_id, code, title, title_vi, level, max_points, order_index, testcase_count, submission_count}` |
| `PATCH /api/admin/contests/{id}/problems/{problem_id}` | body: `max_points` and/or `order_index`; past submissions keep their points |
| `DELETE /api/admin/contests/{id}/problems/{problem_id}` | 204; submissions are kept |
| `GET /api/admin/contests/{id}/submissions?problem_id=&status=&search=&page=&size=` | page of submissions of all students, + `username`, `full_name` |

**More additive fields:** `position` (1-based place in the contest) in the problem list and problem
detail; `username` and `full_name` in submission detail.

**First admin in production:** `python -m scripts.create_admin <username>` (also resets passwords).

**Not built:** F19 (`isolate`). It needs a privileged judge container; the current sandbox
(separate uid, rlimits, no network, read-only root) and its security tests stay in place.

---

## 5. Feature acceptance checklist

What each feature must do, and what checks it. The tests run in CI; go through the "by hand" items
before a demo, together with [MASTER_PLAN.md §12](MASTER_PLAN.md).

| | Must work | Checked by |
|---|---|---|
| F1 | Leaderboard ranks correctly, including ties; hidden when `show_leaderboard=false` | `test_f01_leaderboard.py` |
| F2 | Run shows stdout, TLE for an infinite loop, compile errors for CE; gives no points | `test_f02_runs.py`, `test_samples.py`, `verify_stack.py` |
| F3 | Student can't see problems before the start or submit after the end | `test_f03_contest_status.py`, `pages.test.tsx` |
| F3 | The countdown is right with a wrong PC clock | by hand |
| F4 | C and Java samples give all verdicts; Java TLE uses ×2 time | `test_samples.py` |
| F5 | CSV has the right totals and Vietnamese names | `test_f05_export.py`; opening it in Excel by hand |
| F6 | CSV import creates the users; one bad row → nothing created and the line number shown; a private contest is hidden from others | `test_f06_users.py`, `admin.spec.ts` |
| F7 | Fix a testcase → "Rejudge all" → scores and leaderboard update | `test_f07_rejudge.py`; the whole flow by hand |
| F8 | Solved/attempted counts are right | `test_f01_leaderboard.py` |
| F9 | A float problem accepts `0.3333334` for `0.333333`; a testlib checker works | `test_compare.py`, `test_samples.py` |
| F10 | Sample diff shown on WA; hidden tests show no data | `test_f10_to_f13.py`, `feedback.spec.ts` |
| F11 | Copied solutions with renamed variables get ≥ 0.8 similarity | `test_plagiarism.py`, `verify_stack.py` |
| F12 | Profile numbers match the submissions | `test_f10_to_f13.py` |
| F13 | Announcements can be posted, listed and deleted | `test_f10_to_f13.py` |
| F13 | A new one appears within 60 s without refresh | by hand |
| F14 | No missing keys in either language | `i18n.test.ts` |
| F15 | Refresh the page → code is still there | `pages.test.tsx`, `student.spec.ts` |
| F16 | 30 submissions at once with 3 workers → all judged once, correct verdicts | `verify_stack.py`, `judge/tests/test_db.py` |
| F17 | Practice shows only practice problems, with filters; its contest stays hidden | `test_f17_f18_admin_read.py`, `pages.test.tsx` |
| F18 | Status changes arrive without polling | `test_f17_f18_admin_read.py`, `client.test.ts` |
| F20 | Both themes are readable; the choice survives a reload | `theme.test.ts`, `feedback.spec.ts` |
| F21 | The whole library loads; every problem is in the roadmap once, in both languages; topics show the next problems | `test_f21_roadmap.py`, `lib.test.ts`, `roadmap.spec.ts` |
| F21 | Every reference solution gets the verdict it should | `test_seed_solutions.py` |
| F22 | History has all contests but only the user's own; results never show code | `test_f22_history.py`, `results.test.tsx` |
| F23 | Sign-up works; one mailbox can't make two accounts | `test_f23_registration.py`, `register.spec.ts` |
