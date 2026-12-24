"""Week 6 end-to-end verification and 30-submission load test against the live Compose stack.

Standard library only (runs on Linux and Windows). Expects `docker compose up -d --build --wait
--scale judge=3` with default seed data (`SEED_ON_START=true`).

Verifies:
  1. Sandbox network isolation (user code cannot reach the internet, MASTER_PLAN §12)
  2. F2 custom-input runs (OK stdout, TLE infinite loop, CE syntax error)
  3. F4 C11 & Java 17 submissions (AC) + F10 sample output preview (hidden tests null)
  4. Fork bomb resilience (forkbomb.py does not freeze the judge; next job gets AC)
  5. F16 live load test: 30 concurrent submissions across scaled judge workers, all exact verdicts
  6. F11 plagiarism job queued and completed with high similarity on copied submissions
"""

import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor

API_URL = os.environ.get("SMOKE_API_URL", "http://localhost:8000/api").rstrip("/")
ADMIN_USER = os.environ.get("SMOKE_ADMIN_USER", "admin")
ADMIN_PASS = os.environ.get("SMOKE_ADMIN_PASS", "admin123")
CONTEST_CODE = "project120261"
PROBLEM_CODE = "P_ADD_SUB_MUL_DIV"
LOAD_COUNT = 30
REQUEST_TIMEOUT_S = 15
POLL_TIMEOUT_S = 90
POLL_INTERVAL_S = 0.5
FINAL_SUBMISSION_STATUSES = {"AC", "WA", "TLE", "MLE", "RE", "CE", "PARTIAL", "SE"}
FINAL_RUN_STATUSES = {"DONE", "CE", "SE"}
FINAL_PLAGIARISM_STATUSES = {"DONE", "FAILED"}

CPP_AC = """#include <iostream>
int main() {
    long long a, b;
    if (std::cin >> a >> b) {
        std::cout << a + b << '\\n' << a - b << '\\n' << a * b << '\\n' << a / b << '\\n';
    }
    return 0;
}
"""

C_AC = """#include <stdio.h>
int main(void) {
    long long a, b;
    if (scanf("%lld %lld", &a, &b) == 2) {
        printf("%lld\\n%lld\\n%lld\\n%lld\\n", a + b, a - b, a * b, a / b);
    }
    return 0;
}
"""

JAVA_AC = """import java.util.Scanner;
public class Main {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        if (sc.hasNextLong()) {
            long a = sc.nextLong();
            long b = sc.nextLong();
            System.out.println(a + b);
            System.out.println(a - b);
            System.out.println(a * b);
            System.out.println(a / b);
        }
    }
}
"""

PY_AC = """a, b = map(int, input().split())
print(a + b)
print(a - b)
print(a * b)
print(a // b)
"""

PY_WA = """print(0)
print(0)
print(0)
print(0)
"""

PY_CE = "def broken(\n"
PY_TLE = "while True:\n    pass\n"
PY_FORKBOMB = "import os\nwhile True:\n    os.fork()\n"
PY_NET_PROBE = """import socket
try:
    s = socket.create_connection(("1.1.1.1", 80), timeout=2)
    s.close()
    print("REACHED")
except OSError:
    print("BLOCKED")
"""


class VerifyFailure(Exception):
    pass


def api_json(method: str, path: str, token: str | None = None, body: dict | None = None) -> dict:
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(f"{API_URL}{path}", data=data, method=method)
    req.add_header("Content-Type", "application/json")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    try:
        with urllib.request.urlopen(req, timeout=REQUEST_TIMEOUT_S) as resp:
            return json.loads(resp.read() or b"{}")
    except urllib.error.HTTPError as exc:
        raise VerifyFailure(f"{method} {path} -> {exc.code}: {exc.read().decode()}") from exc


def import_users_csv(admin_token: str, contest_id: int, usernames: list[str]) -> None:
    lines = ["username,full_name,password"]
    for name in usernames:
        lines.append(f"{name},Load User {name},123456")
    csv_bytes = ("\n".join(lines) + "\n").encode("utf-8")

    boundary = "----ojVerifyBoundary7e8f9a"
    parts = [
        f"--{boundary}\r\n"
        f'Content-Disposition: form-data; name="contest_id"\r\n\r\n'
        f"{contest_id}\r\n".encode(),
        f"--{boundary}\r\n"
        f'Content-Disposition: form-data; name="file"; filename="users.csv"\r\n'
        f"Content-Type: text/csv\r\n\r\n".encode()
        + csv_bytes
        + b"\r\n",
        f"--{boundary}--\r\n".encode(),
    ]
    payload = b"".join(parts)
    req = urllib.request.Request(f"{API_URL}/admin/users/import", data=payload, method="POST")
    req.add_header("Authorization", f"Bearer {admin_token}")
    req.add_header("Content-Type", f"multipart/form-data; boundary={boundary}")
    try:
        with urllib.request.urlopen(req, timeout=REQUEST_TIMEOUT_S) as resp:
            result = json.loads(resp.read())
    except urllib.error.HTTPError as exc:
        raise VerifyFailure(f"CSV import failed {exc.code}: {exc.read().decode()}") from exc
    if result.get("errors"):
        raise VerifyFailure(f"CSV import returned errors: {result['errors']}")


def login(username: str, password: str) -> str:
    return api_json("POST", "/auth/login", body={"username": username, "password": password})[
        "token"
    ]


def wait_submission(token: str, submission_id: int) -> dict:
    deadline = time.monotonic() + POLL_TIMEOUT_S
    while True:
        sub = api_json("GET", f"/submissions/{submission_id}", token)
        if sub["status"] in FINAL_SUBMISSION_STATUSES:
            return sub
        if time.monotonic() > deadline:
            raise VerifyFailure(f"submission {submission_id} stuck in {sub['status']}")
        time.sleep(POLL_INTERVAL_S)


def wait_run(token: str, run_id: int) -> dict:
    deadline = time.monotonic() + POLL_TIMEOUT_S
    while True:
        run = api_json("GET", f"/runs/{run_id}", token)
        if run["status"] in FINAL_RUN_STATUSES:
            return run
        if time.monotonic() > deadline:
            raise VerifyFailure(f"run {run_id} stuck in {run['status']}")
        time.sleep(POLL_INTERVAL_S)


def wait_plagiarism(admin_token: str, job_id: int) -> dict:
    deadline = time.monotonic() + POLL_TIMEOUT_S
    while True:
        report = api_json("GET", f"/admin/plagiarism/{job_id}", admin_token)
        if report["status"] in FINAL_PLAGIARISM_STATUSES:
            return report
        if time.monotonic() > deadline:
            raise VerifyFailure(f"plagiarism job {job_id} stuck in {report['status']}")
        time.sleep(POLL_INTERVAL_S)


def verify() -> str:
    admin_token = login(ADMIN_USER, ADMIN_PASS)
    contests = api_json("GET", "/contests?size=100", admin_token)["items"]
    contest = next((c for c in contests if c["code"] == CONTEST_CODE), None)
    if contest is None:
        raise VerifyFailure(f"contest {CONTEST_CODE} not found")
    cid = contest["id"]

    query = urllib.parse.urlencode({"search": PROBLEM_CODE, "size": 100})
    problems = api_json("GET", f"/contests/{cid}/problems?{query}", admin_token)["items"]
    problem = next((p for p in problems if p["code"] == PROBLEM_CODE), None)
    if problem is None:
        raise VerifyFailure(f"problem {PROBLEM_CODE} not found")
    pid = problem["id"]
    max_points = problem["max_points"]

    # Import 34 disposable students: 30 for the concurrent load burst, 4 for feature/security checks
    # so per-user cooldowns never slow down the suite.
    load_users = [f"load_u{i:02d}" for i in range(1, LOAD_COUNT + 1)]
    aux_users = [f"aux_u{i:02d}" for i in range(1, 5)]
    import_users_csv(admin_token, cid, [*load_users, *aux_users])

    with ThreadPoolExecutor(max_workers=10) as pool:
        load_tokens = list(pool.map(lambda u: login(u, "123456"), load_users))
        aux_tokens = list(pool.map(lambda u: login(u, "123456"), aux_users))

    run_path = f"/contests/{cid}/problems/{pid}/run"
    submit_path = f"/contests/{cid}/problems/{pid}/submit"

    # 1. Network isolation + F2 custom-input runs (fired together using the 4 aux users).
    r_net = api_json(
        "POST", run_path, aux_tokens[0], {"language": "python3", "source_code": PY_NET_PROBE}
    )["run_id"]
    r_ok = api_json(
        "POST",
        run_path,
        aux_tokens[1],
        {"language": "python3", "source_code": PY_AC, "input": "10 4\n"},
    )["run_id"]
    r_tle = api_json(
        "POST", run_path, aux_tokens[2], {"language": "python3", "source_code": PY_TLE}
    )["run_id"]
    r_ce = api_json("POST", run_path, aux_tokens[3], {"language": "python3", "source_code": PY_CE})[
        "run_id"
    ]

    net_res = wait_run(aux_tokens[0], r_net)
    if (net_res["status"], net_res["verdict"], net_res["stdout"]) != ("DONE", "OK", "BLOCKED\n"):
        raise VerifyFailure(f"network isolation check failed: {net_res}")

    ok_res = wait_run(aux_tokens[1], r_ok)
    if (ok_res["status"], ok_res["verdict"], ok_res["stdout"]) != (
        "DONE",
        "OK",
        "14\n6\n40\n2\n",
    ):
        raise VerifyFailure(f"F2 OK run failed: {ok_res}")

    tle_res = wait_run(aux_tokens[2], r_tle)
    if (tle_res["status"], tle_res["verdict"]) != ("DONE", "TLE"):
        raise VerifyFailure(f"F2 TLE run failed: {tle_res}")

    ce_res = wait_run(aux_tokens[3], r_ce)
    if ce_res["status"] != "CE" or not ce_res.get("compile_output"):
        raise VerifyFailure(f"F2 CE run failed: {ce_res}")

    # 2. F4 C11 & Java 17 AC + F10 sample output preview + Fork bomb resilience.
    s_c = api_json("POST", submit_path, aux_tokens[0], {"language": "c11", "source_code": C_AC})[
        "submission_id"
    ]
    s_java = api_json(
        "POST", submit_path, aux_tokens[1], {"language": "java17", "source_code": JAVA_AC}
    )["submission_id"]
    s_fork = api_json(
        "POST", submit_path, aux_tokens[2], {"language": "python3", "source_code": PY_FORKBOMB}
    )["submission_id"]

    res_c = wait_submission(aux_tokens[0], s_c)
    res_java = wait_submission(aux_tokens[1], s_java)
    res_fork = wait_submission(aux_tokens[2], s_fork)
    if res_c["status"] != "AC" or res_c["score"] != max_points:
        raise VerifyFailure(f"C11 submission failed: {res_c}")
    if res_java["status"] != "AC" or res_java["score"] != max_points:
        raise VerifyFailure(f"Java 17 submission failed: {res_java}")
    if res_fork["status"] not in {"RE", "TLE", "MLE"}:
        raise VerifyFailure(f"forkbomb unexpected verdict: {res_fork}")

    # F10 check: sample test 1 has output preview; hidden test 2 has sample=None.
    results_c = res_c["results"]
    if not results_c[0]["is_sample"] or not results_c[0]["sample"]["output"]:
        raise VerifyFailure(f"F10 sample preview missing: {results_c[0]}")
    if results_c[1]["is_sample"] or results_c[1]["sample"] is not None:
        raise VerifyFailure(f"F10 hidden test leaked sample block: {results_c[1]}")

    # Next submission after fork bomb must still succeed cleanly.
    s_after = api_json(
        "POST", submit_path, aux_tokens[3], {"language": "python3", "source_code": PY_AC}
    )["submission_id"]
    res_after = wait_submission(aux_tokens[3], s_after)
    if res_after["status"] != "AC":
        raise VerifyFailure(f"submission after fork bomb failed: {res_after}")

    # 3. F16 live load test: 30 submissions fired concurrently across scaled judge workers.
    variants = [
        ("cpp17", CPP_AC, "AC", max_points),
        ("python3", PY_AC, "AC", max_points),
        ("c11", C_AC, "AC", max_points),
        ("python3", PY_WA, "WA", 0),
        ("python3", PY_CE, "CE", 0),
    ]
    load_start = time.monotonic()

    def _fire(idx: int) -> tuple[str, int, str, int]:
        lang, src, exp_status, exp_score = variants[idx % len(variants)]
        token = load_tokens[idx]
        sid = api_json("POST", submit_path, token, {"language": lang, "source_code": src})[
            "submission_id"
        ]
        return token, sid, exp_status, exp_score

    with ThreadPoolExecutor(max_workers=15) as pool:
        submitted = list(pool.map(_fire, range(LOAD_COUNT)))

    for token, sid, exp_status, exp_score in submitted:
        sub = wait_submission(token, sid)
        if sub["status"] != exp_status or sub["score"] != exp_score:
            raise VerifyFailure(
                f"load submission {sid}: expected ({exp_status}, {exp_score}), "
                f"got ({sub['status']}, {sub['score']})"
            )
    load_elapsed = time.monotonic() - load_start

    # 4. F11 live plagiarism check on the contest problem (many identical AC submissions exist).
    plag_job_id = api_json("POST", f"/admin/contests/{cid}/problems/{pid}/plagiarism", admin_token)[
        "job_id"
    ]
    report = wait_plagiarism(admin_token, plag_job_id)
    if report["status"] != "DONE" or not report["pairs"]:
        raise VerifyFailure(f"F11 plagiarism job failed or found no pairs: {report}")
    if report["pairs"][0]["similarity"] < 0.8:
        raise VerifyFailure(f"F11 expected similarity >= 0.8, got {report['pairs'][0]}")

    return (
        f"net=BLOCKED, F2=OK/TLE/CE, F4=C11+Java17 AC, F10=sample preview OK, "
        f"forkbomb={res_fork['status']}+recovered, F16={LOAD_COUNT} jobs in {load_elapsed:.1f}s, "
        f"F11={len(report['pairs'])} pairs (max sim {report['pairs'][0]['similarity']:.2f})"
    )


def main() -> int:
    try:
        summary = verify()
    except VerifyFailure as exc:
        sys.stderr.write(f"VERIFY FAIL: {exc}\n")
        return 1
    sys.stdout.write(f"VERIFY PASS: {summary}\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
