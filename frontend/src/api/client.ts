const API_BASE_URL: string = import.meta.env.VITE_API_BASE_URL ?? 'http://localhost:8000/api'

export const TOKEN_KEY = 'oj_token'

export class ApiError extends Error {
  readonly status: number
  readonly code: string

  constructor(status: number, code: string, message: string) {
    super(message)
    this.name = 'ApiError'
    this.status = status
    this.code = code
  }
}

type Query = Record<string, string | number | null | undefined>

interface RequestOptions {
  method?: string
  body?: unknown
  query?: Query
  signal?: AbortSignal
}

let onUnauthorized: () => void = () => {}

/** Called once per 401 of a request that carried a token (expired or revoked session). */
export function setUnauthorizedHandler(handler: () => void) {
  onUnauthorized = handler
}

function buildUrl(path: string, query?: Query): string {
  const params = new URLSearchParams()
  for (const [key, value] of Object.entries(query ?? {})) {
    if (value !== undefined && value !== null && value !== '') params.set(key, String(value))
  }
  const text = params.toString()
  return `${API_BASE_URL}${path}${text ? `?${text}` : ''}`
}

async function toApiError(response: Response): Promise<ApiError> {
  try {
    // Every API error is { "error": { "code", "message" } }.
    const { error } = (await response.json()) as { error?: { code?: string; message?: string } }
    if (error?.code) return new ApiError(response.status, error.code, error.message ?? '')
  } catch {
    // Not JSON: a proxy answered instead of the API.
  }
  const code = response.status === 413 ? 'FILE_TOO_LARGE' : 'HTTP_ERROR'
  return new ApiError(response.status, code, response.statusText)
}

export async function apiFetch(path: string, options: RequestOptions = {}): Promise<Response> {
  const { method = 'GET', body, query, signal } = options
  const headers = new Headers()
  const token = localStorage.getItem(TOKEN_KEY)
  if (token) headers.set('Authorization', `Bearer ${token}`)

  const isForm = body instanceof FormData
  // The browser must set the multipart boundary itself.
  if (body !== undefined && !isForm) headers.set('Content-Type', 'application/json')

  let response: Response
  try {
    response = await fetch(buildUrl(path, query), {
      method,
      headers,
      signal,
      body: body === undefined ? undefined : isForm ? body : JSON.stringify(body),
    })
  } catch (error) {
    if (signal?.aborted) throw error
    throw new ApiError(0, 'NETWORK_ERROR', 'Could not reach the server')
  }
  if (!response.ok) {
    // Ignore a late 401 of an old session when the user has already signed in again.
    if (response.status === 401 && token && token === localStorage.getItem(TOKEN_KEY)) {
      onUnauthorized()
    }
    throw await toApiError(response)
  }
  return response
}

export async function api<T>(path: string, options?: RequestOptions): Promise<T> {
  const response = await apiFetch(path, options)
  return response.status === 204 ? (undefined as T) : ((await response.json()) as T)
}
