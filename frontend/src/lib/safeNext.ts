/** Only paths inside the app: `?next=//evil.example` must not leave the site. */
export function safeNext(next: string | null): string {
  if (!next?.startsWith('/')) return '/'
  const url = URL.parse(next, window.location.origin)
  return url?.origin === window.location.origin && !/^\/(login|register)/.test(url.pathname)
    ? url.pathname + url.search
    : '/'
}

/** `path` that remembers where to go after signing in. */
export const withNext = (path: string, next: string) =>
  next === '/' ? path : `${path}?next=${encodeURIComponent(next)}`
