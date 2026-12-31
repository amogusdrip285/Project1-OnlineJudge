
import type { ApiErrorResponse } from "./types";

const API_BASE_URL = (
  import.meta.env.VITE_API_BASE_URL || "http://localhost:8000/api"
).replace(/\/+$/, "");

const TOKEN_KEY = "oj_token";

interface RequestOptions extends Omit<RequestInit, "headers"> {
  headers?: HeadersInit;
  /**
   * Set false for public requests such as login.
   * When false, no JWT is attached and 401 does not trigger redirect.
   */
  auth?: boolean;
}

interface ErrorBody {
  code?: string;
  message?: string;
  error?: ApiErrorResponse;
}

export class ApiError extends Error {
  status: number;
  code: string;

  constructor(status: number, code: string, message: string) {
    super(message);
    this.name = "ApiError";
    this.status = status;
    this.code = code;
  }
}

function getToken(): string | null {
  return localStorage.getItem(TOKEN_KEY);
}

export function setToken(token: string): void {
  localStorage.setItem(TOKEN_KEY, token);
}

export function clearToken(): void {
  localStorage.removeItem(TOKEN_KEY);
}

function redirectToLogin(): void {
  const currentPath =
    window.location.pathname +
    window.location.search +
    window.location.hash;

  // Avoid redirecting repeatedly if already on the login page.
  if (window.location.pathname === "/login") {
    return;
  }

  const next = encodeURIComponent(currentPath);
  window.location.replace(`/login?next=${next}`);
}

async function readResponseBody(
  response: Response,
): Promise<unknown> {
  if (response.status === 204) {
    return null;
  }

  const contentType = response.headers.get("content-type");

  if (!contentType?.includes("application/json")) {
    return null;
  }

  try {
    return await response.json();
  } catch {
    return null;
  }
}

function createApiError(
  status: number,
  body: unknown,
): ApiError {
  const data = (body ?? {}) as ErrorBody;

  // Support the API error envelope and its nested error object.
  const errorData = data.error ?? data;

  if (status === 413) {
    return new ApiError(
      status,
      errorData.code || "SOURCE_TOO_LARGE",
      "Source code is too large (max 64 KB)",
    );
  }

  return new ApiError(
    status,
    errorData.code || "HTTP_ERROR",
    errorData.message || `Request failed with status ${status}`,
  );
}

export async function apiRequest<T>(
  path: string,
  options: RequestOptions = {},
): Promise<T> {
  const {
    auth = true,
    headers: customHeaders,
    ...requestOptions
  } = options;

  const headers = new Headers(customHeaders);

  if (!headers.has("Accept")) {
    headers.set("Accept", "application/json");
  }

  if (
    requestOptions.body &&
    !(requestOptions.body instanceof FormData) &&
    !headers.has("Content-Type")
  ) {
    headers.set("Content-Type", "application/json");
  }

  if (auth) {
    const token = getToken();

    if (token) {
      headers.set("Authorization", `Bearer ${token}`);
    }
  }

  let response: Response;

  try {
    response = await fetch(`${API_BASE_URL}${path}`, {
      ...requestOptions,
      headers,
    });
  } catch {
    throw new ApiError(
      0,
      "NETWORK_ERROR",
      "Cannot connect to the server. Please try again.",
    );
  }

  const body = await readResponseBody(response);

  if (!response.ok) {
    const error = createApiError(response.status, body);

    if (response.status === 401 && auth) {
      clearToken();
      redirectToLogin();
    }

    throw error;
  }

  return body as T;
}
