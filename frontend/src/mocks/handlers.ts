
import { http, HttpResponse } from "msw";
import {
  mockUsers,
  mockContest,
  mockProblems,
  mockSubmissionSeeds,
} from "./data";

const API = "*/api";

type User = {
  id: number;
  username: string;
  full_name: string;
  role: "admin" | "student";
};

type Verdict =
  | "PENDING"
  | "JUDGING"
  | "AC"
  | "WA"
  | "TLE"
  | "MLE"
  | "RE"
  | "CE"
  | "PARTIAL"
  | "SE";

type LocalSubmission = {
  id: number;
  user_id: number;
  contest_id: number;
  problem_id: number;
  language: "cpp17" | "python3";
  source_code: string;
  status: Verdict;
  score: number;
  max_points: number;
  tests_passed: number;
  tests_total: number;
  time_ms: number | null;
  memory_kb: number | null;
  compile_output: string | null;
  created_at: string;
  judged_at: string | null;
  results: {
    order_index: number;
    verdict: "AC" | "WA" | "TLE" | "MLE" | "RE";
    time_ms: number;
    memory_kb: number;
  }[];
  poll_count: number;
};

const contestId = 1;

const users: User[] = mockUsers.map((user, index) => ({
  id: index + 1,
  username: user.username,
  full_name: user.full_name,
  role: user.role,
}));

const problemId = (index: number) => 10 + index;

const getProblem = (id: number) =>
  mockProblems.find((_, index) => problemId(index) === id);

const getUserFromRequest = (request: Request): User | undefined => {
  const authorization = request.headers.get("Authorization");

  if (!authorization?.startsWith("Bearer ")) {
    return undefined;
  }

  const token = authorization.slice("Bearer ".length);
  const username = token.replace("mock-token:", "");

  return users.find((user) => user.username === username);
};

const errorResponse = (
  status: number,
  code: string,
  message: string,
) =>
  HttpResponse.json(
    {
      error: { code, message },
    },
    { status },
  );

const unauthorized = () =>
  errorResponse(401, "UNAUTHORIZED", "Authentication required");

const notFound = () =>
  errorResponse(404, "NOT_FOUND", "Resource not found");

const paginate = <T,>(items: T[], page: number, size: number) => {
  const safePage = Math.max(1, page);
  const safeSize = Math.min(100, Math.max(1, size));
  const start = (safePage - 1) * safeSize;

  return {
    items: items.slice(start, start + safeSize),
    page: safePage,
    size: safeSize,
    total: items.length,
  };
};

const now = () => new Date().toISOString();

const submissions: LocalSubmission[] = mockSubmissionSeeds.map(
  (seed, index) => {
    const problemIndex = mockProblems.findIndex(
      (problem) => problem.code === seed.problem_code,
    );

    const id = 1001 + index;

    return {
      id,
      user_id: users.find((user) => user.username === seed.username)!.id,
      contest_id: contestId,
      problem_id: problemId(problemIndex),
      language: "cpp17",
      source_code: "// Mock source code",
      status: seed.status,
      score: seed.score,
      max_points: seed.max_points,
      tests_passed: seed.tests_passed,
      tests_total: seed.tests_total,
      time_ms: seed.status === "AC" ? 12 : null,
      memory_kb: seed.status === "AC" ? 3420 : null,
      compile_output:
        seed.status === "CE" ? "Mock compilation error" : null,
      created_at: new Date(Date.now() - (index + 1) * 60_000).toISOString(),
      judged_at: now(),
      results: [],
      poll_count: 0,
    };
  },
);

let nextSubmissionId = 2000;

const getBestScore = (userId: number, pid: number) => {
  const matching = submissions.filter(
    (submission) =>
      submission.user_id === userId &&
      submission.contest_id === contestId &&
      submission.problem_id === pid,
  );

  return matching.reduce(
    (best, submission) => Math.max(best, submission.score),
    0,
  );
};

const getSubmissionDetail = (submission: LocalSubmission) => ({
  id: submission.id,
  contest_id: submission.contest_id,
  problem_id: submission.problem_id,
  problem_title:
    getProblem(submission.problem_id)?.title ?? "Unknown problem",
  language: submission.language,
  source_code: submission.source_code,
  status: submission.status,
  score: submission.score,
  max_points: submission.max_points,
  tests_passed: submission.tests_passed,
  tests_total: submission.tests_total,
  time_ms: submission.time_ms,
  memory_kb: submission.memory_kb,
  compile_output: submission.compile_output,
  created_at: submission.created_at,
  judged_at: submission.judged_at,
  results: submission.results,
});

export const handlers = [
  // POST /api/auth/login
  http.post(`${API}/auth/login`, async ({ request }) => {
    const body = (await request.json()) as {
      username?: string;
      password?: string;
    };

    const account = mockUsers.find(
      (user) =>
        user.username === body.username &&
        user.password === body.password,
    );

    if (!account) {
      return errorResponse(401, "UNAUTHORIZED", "Invalid username or password");
    }

    const user = users.find(
      (item) => item.username === account.username,
    )!;

    return HttpResponse.json({
      token: `mock-token:${user.username}`,
      user,
    });
  }),

  // GET /api/auth/me
  http.get(`${API}/auth/me`, ({ request }) => {
    const user = getUserFromRequest(request);

    if (!user) return unauthorized();

    return HttpResponse.json(user);
  }),

  // GET /api/contests
  http.get(`${API}/contests`, ({ request }) => {
    const user = getUserFromRequest(request);

    if (!user) return unauthorized();

    const url = new URL(request.url);
    const page = Number(url.searchParams.get("page") ?? 1);
    const size = Number(url.searchParams.get("size") ?? 5);

    const contest = {
      id: contestId,
      code: mockContest.code,
      title: mockContest.title,
      start_time: mockContest.start_time,
      end_time: mockContest.end_time,
      problem_count: mockProblems.length,
    };

    return HttpResponse.json(
      paginate([contest], page, size),
    );
  }),

  // GET /api/contests/:contest_id
  http.get(`${API}/contests/:contest_id`, ({ params, request }) => {
    const user = getUserFromRequest(request);

    if (!user) return unauthorized();
    if (String(params.contest_id) !== String(contestId)) return notFound();

    return HttpResponse.json({
      id: contestId,
      code: mockContest.code,
      title: mockContest.title,
      description: "Weekly exercises",
      start_time: mockContest.start_time,
      end_time: mockContest.end_time,
    });
  }),

  // GET /api/contests/:contest_id/problems
  http.get(
    `${API}/contests/:contest_id/problems`,
    ({ params, request }) => {
      const user = getUserFromRequest(request);

      if (!user) return unauthorized();
      if (String(params.contest_id) !== String(contestId)) return notFound();

      const url = new URL(request.url);
      const search = (url.searchParams.get("search") ?? "").toLowerCase();
      const page = Number(url.searchParams.get("page") ?? 1);
      const size = Number(url.searchParams.get("size") ?? 5);

      const filtered = mockProblems
        .filter(
          (problem) =>
            problem.title.toLowerCase().includes(search) ||
            problem.code.toLowerCase().includes(search),
        )
        .sort((a, b) => a.order_index - b.order_index);

      const items = filtered.map((problem) => {
        const index = mockProblems.indexOf(problem);
        const pid = problemId(index);
        const pointsEarned = getBestScore(user.id, pid);

        return {
          id: pid,
          code: problem.code,
          title: problem.title,
          level: problem.level,
          max_points: problem.max_points,
          points_earned: pointsEarned,
          is_complete: pointsEarned === problem.max_points,
        };
      });

      const result = paginate(items, page, size);
      const allItems = mockProblems.map((problem, index) => ({
        max_points: problem.max_points,
        points_earned: getBestScore(user.id, problemId(index)),
      }));

      return HttpResponse.json({
        ...result,
        total_points_earned: allItems.reduce(
          (sum, item) => sum + item.points_earned,
          0,
        ),
        total_max_points: allItems.reduce(
          (sum, item) => sum + item.max_points,
          0,
        ),
      });
    },
  ),

  // GET /api/contests/:contest_id/problems/:problem_id
  http.get(
    `${API}/contests/:contest_id/problems/:problem_id`,
    ({ params, request }) => {
      const user = getUserFromRequest(request);

      if (!user) return unauthorized();
      if (String(params.contest_id) !== String(contestId)) return notFound();

      const pid = Number(params.problem_id);
      const problem = getProblem(pid);

      if (!problem) return notFound();

      return HttpResponse.json({
        id: pid,
        code: problem.code,
        title: problem.title,
        statement_md: problem.description,
        level: problem.level,
        time_limit_ms: problem.time_limit_ms,
        memory_limit_mb: problem.memory_limit_mb,
        max_points: problem.max_points,
        points_earned: getBestScore(user.id, pid),
        samples: [
          {
            input: "3 5\n",
            output: "8\n-2\n15\n0\n",
          },
        ],
        languages: ["cpp17", "python3"],
      });
    },
  ),

  // POST /api/contests/:contest_id/problems/:problem_id/submit
  http.post(
    `${API}/contests/:contest_id/problems/:problem_id/submit`,
    async ({ params, request }) => {
      const user = getUserFromRequest(request);

      if (!user) return unauthorized();
      if (String(params.contest_id) !== String(contestId)) return notFound();

      const pid = Number(params.problem_id);
      const problem = getProblem(pid);

      if (!problem) return notFound();

      const body = (await request.json()) as {
        language?: "cpp17" | "python3";
        source_code?: string;
      };

      if (
        !body.language ||
        !["cpp17", "python3"].includes(body.language) ||
        typeof body.source_code !== "string" ||
        !body.source_code.trim()
      ) {
        return errorResponse(
          400,
          "VALIDATION_ERROR",
          "language and source_code are required",
        );
      }

      if (new TextEncoder().encode(body.source_code).length > 65536) {
        return errorResponse(
          413,
          "SOURCE_TOO_LARGE",
          "Source code is too large (max 64 KB)",
        );
      }

      const recentSubmission = submissions.find(
        (submission) =>
          submission.user_id === user.id &&
          Date.now() - new Date(submission.created_at).getTime() < 5000,
      );

      if (recentSubmission) {
        return errorResponse(
          429,
          "RATE_LIMITED",
          "Please wait before submitting again",
        );
      }

      const submission: LocalSubmission = {
        id: nextSubmissionId++,
        user_id: user.id,
        contest_id: contestId,
        problem_id: pid,
        language: body.language,
        source_code: body.source_code,
        status: "PENDING",
        score: 0,
        max_points: problem.max_points,
        tests_passed: 0,
        tests_total: problem.test_count,
        time_ms: null,
        memory_kb: null,
        compile_output: null,
        created_at: now(),
        judged_at: null,
        results: [],
        poll_count: 0,
      };

      submissions.unshift(submission);

      return HttpResponse.json(
        {
          submission_id: submission.id,
          status: submission.status,
        },
        { status: 201 },
      );
    },
  ),

  // GET /api/contests/:contest_id/submissions
  http.get(
    `${API}/contests/:contest_id/submissions`,
    ({ params, request }) => {
      const user = getUserFromRequest(request);

      if (!user) return unauthorized();
      if (String(params.contest_id) !== String(contestId)) return notFound();

      const url = new URL(request.url);
      const page = Number(url.searchParams.get("page") ?? 1);
      const size = Number(url.searchParams.get("size") ?? 10);
      const problemFilter = url.searchParams.get("problem_id");
      const userFilter = url.searchParams.get("user_id");

      let filtered = submissions.filter(
        (submission) => submission.contest_id === contestId,
      );

      if (user.role !== "admin") {
        filtered = filtered.filter(
          (submission) => submission.user_id === user.id,
        );
      } else if (userFilter) {
        filtered = filtered.filter(
          (submission) => submission.user_id === Number(userFilter),
        );
      }

      if (problemFilter) {
        filtered = filtered.filter(
          (submission) =>
            submission.problem_id === Number(problemFilter),
        );
      }

      const items = filtered
        .sort(
          (a, b) =>
            new Date(b.created_at).getTime() -
            new Date(a.created_at).getTime(),
        )
        .map((submission) => ({
          id: submission.id,
          problem_id: submission.problem_id,
          problem_title:
            getProblem(submission.problem_id)?.title ?? "Unknown problem",
          language: submission.language,
          status: submission.status,
          score: submission.score,
          max_points: submission.max_points,
          tests_passed: submission.tests_passed,
          tests_total: submission.tests_total,
          time_ms: submission.time_ms,
          memory_kb: submission.memory_kb,
          created_at: submission.created_at,
        }));

      return HttpResponse.json(paginate(items, page, size));
    },
  ),

  // GET /api/submissions/:submission_id
  http.get(
    `${API}/submissions/:submission_id`,
    ({ params, request }) => {
      const user = getUserFromRequest(request);

      if (!user) return unauthorized();

      const submission = submissions.find(
        (item) => item.id === Number(params.submission_id),
      );

      if (
        !submission ||
        (user.role !== "admin" && submission.user_id !== user.id)
      ) {
        return notFound();
      }

      // Mô phỏng Judge: PENDING -> JUDGING -> AC.
      if (
        submission.status === "PENDING" ||
        submission.status === "JUDGING"
      ) {
        submission.poll_count += 1;

        if (submission.poll_count === 2) {
          submission.status = "JUDGING";
        }

        if (submission.poll_count >= 3) {
          submission.status = "AC";
          submission.score = submission.max_points;
          submission.tests_passed = submission.tests_total;
          submission.time_ms = 12;
          submission.memory_kb = 3420;
          submission.judged_at = now();
          submission.results = Array.from(
            { length: submission.tests_total },
            (_, index) => ({
              order_index: index + 1,
              verdict: "AC" as const,
              time_ms: 3,
              memory_kb: 3300,
            }),
          );
        }
      }

      return HttpResponse.json(getSubmissionDetail(submission));
    },
  ),
];
