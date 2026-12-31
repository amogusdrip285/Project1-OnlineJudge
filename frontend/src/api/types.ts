
/* =========================
   COMMON TYPES
========================= */

export interface ApiErrorResponse {
  code: string;
  message: string;
}

export interface ApiErrorData {
  status: number;
  code: string;
  message: string;
}

export interface PaginatedResponse<T> {
  items: T[];
  page: number;
  size: number;
  total: number;
}

/* =========================
   AUTH TYPES
========================= */

export type UserRole = "admin" | "student";

export interface User {
  id: number;
  username: string;
  full_name: string;
  role: UserRole;
}

export interface LoginRequest {
  username: string;
  password: string;
}

export interface LoginResponse {
  token: string;
  user: User;
}

/* =========================
   CONTEST TYPES
========================= */

export interface Contest {
  id: number;
  code: string;
  title: string;
  start_time: string;
  end_time: string;
  problem_count: number;
}

export interface ContestDetail {
  id: number;
  code: string;
  title: string;
  description: string;
  start_time: string;
  end_time: string;
}

/* =========================
   PROBLEM TYPES
========================= */

export type ProblemLevel = "easy" | "medium" | "hard";

export interface Problem {
  id: number;
  code: string;
  title: string;
  level: ProblemLevel;
  max_points: number;
  points_earned: number;
  is_complete: boolean;
}

export interface ProblemSample {
  input: string;
  output: string;
}

export interface ProblemDetail {
  id: number;
  code: string;
  title: string;
  statement_md: string;
  level: ProblemLevel;
  time_limit_ms: number;
  memory_limit_mb: number;
  max_points: number;
  points_earned: number;
  samples: ProblemSample[];
  languages: string[];
}

export interface ProblemsResponse
  extends PaginatedResponse<Problem> {
  total_points_earned: number;
  total_max_points: number;
}

/* =========================
   SUBMISSION TYPES
========================= */

export type SubmissionStatus =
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

export interface SubmitRequest {
  language: string;
  source_code: string;
}

export interface SubmitResponse {
  submission_id: number;
  status: SubmissionStatus;
}

export interface Submission {
  id: number;
  problem_id: number;
  problem_title: string;
  language: string;
  status: SubmissionStatus;
  score: number;
  max_points: number;
  tests_passed: number;
  tests_total: number;
  time_ms: number;
  memory_kb: number;
  created_at: string;
}

export interface SubmissionResult {
  order_index: number;
  verdict: string;
  time_ms: number;
  memory_kb: number;
}

export interface SubmissionDetail {
  id: number;
  contest_id: number;
  problem_id: number;
  problem_title: string;
  language: string;
  source_code: string;
  status: SubmissionStatus;
  score: number;
  max_points: number;
  tests_passed: number;
  tests_total: number;
  time_ms: number;
  memory_kb: number;
  compile_output: string | null;
  created_at: string;
  judged_at: string | null;
  results: SubmissionResult[];
}
