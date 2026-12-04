
const API_BASE_URL =
  import.meta.env.VITE_API_BASE_URL ?? "http://localhost:8000/api";

const TOKEN_KEY = "oj_token";

interface ApiErrorBody {
  code?: string;
  message?: string;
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

interface RequestOptions extends RequestInit {
  skipAuth?: boolean;
}

export async function apiRequest<T>(
  path: string,
  options: RequestOptions = {},
): Promise<T> {
  const { skipAuth = false, headers, ...requestOptions } = options;

  const token = localStorage.getItem(TOKEN_KEY);

  const requestHeaders = new Headers(headers);

  if (requestOptions.body && !requestHeaders.has("Content-Type")) {
    requestHeaders.set("Content-Type", "application/json");
  }

  if (token && !skipAuth) {
    requestHeaders.set("Authorization", `Bearer ${token}`);
  }

  const response = await fetch(`${API_BASE_URL}${path}`, {
    ...requestOptions,
    headers: requestHeaders,
  });

  if (response.status === 401 && !skipAuth) {
    localStorage.removeItem(TOKEN_KEY);

    const next = window.location.pathname + window.location.search;

    window.location.replace(
      `/login?next=${encodeURIComponent(next)}`,
    );
  }

  if (!response.ok) {
    let errorBody: ApiErrorBody = {};

    try {
      errorBody = await response.json();
    } catch {
      // Response does not contain valid JSON.
    }

    const code = errorBody.code ?? "HTTP_ERROR";

    const message =
      response.status === 413
        ? "Source code is too large (max 64 KB)"
        : errorBody.message ?? response.statusText ?? "Request failed";

    throw new ApiError(response.status, code, message);
  }

  if (response.status === 204) {
    return undefined as T;
  }

  return (await response.json()) as T;
}
