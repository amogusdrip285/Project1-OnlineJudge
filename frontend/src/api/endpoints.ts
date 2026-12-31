
import { apiRequest } from "./client";

import type {
  User,
  LoginResponse,
  Contest,
  ContestDetail,
  ProblemDetail,
  ProblemsResponse,
  SubmitRequest,
  SubmitResponse,
  Submission,
  SubmissionDetail,
  PaginatedResponse,
} from "./types";

type Id = string | number;

interface ListParams {
  page?: number;
  size?: number;
  search?: string;
}

interface SubmissionListParams {
  page?: number;
  size?: number;
  problem_id?: number;
  user_id?: number;
}

function buildQuery<T extends object>(params?: T): string {
  if (!params) return "";

  const searchParams = new URLSearchParams();

  Object.entries(params).forEach(([key, value]) => {
    if (value !== undefined && value !== "") {
      searchParams.set(key, String(value));
    }
  });

  const query = searchParams.toString();

  return query ? `?${query}` : "";
}

// AUTH

export function login(
  credentials: { username: string; password: string },
): Promise<LoginResponse> {
  return apiRequest<LoginResponse>("/auth/login", {
    method: "POST",
    body: JSON.stringify(credentials),
    auth: false,
  });
}

export function me(): Promise<User> {
  return apiRequest<User>("/auth/me");
}

// CONTESTS

export function listContests(
  params?: Pick<ListParams, "page" | "size">,
): Promise<PaginatedResponse<Contest>> {
  return apiRequest<PaginatedResponse<Contest>>(
    `/contests${buildQuery(params)}`,
  );
}

export function getContest(
  contestId: Id,
): Promise<ContestDetail> {
  return apiRequest<ContestDetail>(
    `/contests/${encodeURIComponent(String(contestId))}`,
  );
}

// PROBLEMS

export function listProblems(
  contestId: Id,
  params?: ListParams,
): Promise<ProblemsResponse> {
  return apiRequest<ProblemsResponse>(
    `/contests/${encodeURIComponent(String(contestId))}/problems${buildQuery(params)}`,
  );
}

export function getProblem(
  contestId: Id,
  problemId: Id,
): Promise<ProblemDetail> {
  return apiRequest<ProblemDetail>(
    `/contests/${encodeURIComponent(String(contestId))}/problems/${encodeURIComponent(String(problemId))}`,
  );
}

// SUBMISSIONS

export function submit(
  contestId: Id,
  problemId: Id,
  payload: SubmitRequest,
): Promise<SubmitResponse> {
  return apiRequest<SubmitResponse>(
    `/contests/${encodeURIComponent(String(contestId))}/problems/${encodeURIComponent(String(problemId))}/submit`,
    {
      method: "POST",
      body: JSON.stringify(payload),
    },
  );
}

export function listSubmissions(
  contestId: Id,
  params?: SubmissionListParams,
): Promise<PaginatedResponse<Submission>> {
  return apiRequest<PaginatedResponse<Submission>>(
    `/contests/${encodeURIComponent(String(contestId))}/submissions${buildQuery(params)}`,
  );
}

export function getSubmission(
  submissionId: Id,
): Promise<SubmissionDetail> {
  return apiRequest<SubmissionDetail>(
    `/submissions/${encodeURIComponent(String(submissionId))}`,
  );
}
