import { useCallback, useEffect, useLayoutEffect, useRef, useState } from 'react'
import { useSearchParams } from 'react-router-dom'

/** Milliseconds "now" on the server's clock, ticking every second (F3: the student's own clock
 *  may be wrong). `receivedAt` is the local time at which `serverTime` arrived. */
export function useServerNow(serverTime: string | undefined, receivedAt: number): number {
  const [now, setNow] = useState(() => Date.now())
  useEffect(() => {
    const timer = setInterval(() => setNow(Date.now()), 1000)
    return () => clearInterval(timer)
  }, [])
  const offset = serverTime && receivedAt ? Date.parse(serverTime) - receivedAt : 0
  return Math.max(now, receivedAt) + offset
}

export function useDebounced<T>(value: T, delay = 250): T {
  const [debounced, setDebounced] = useState(value)
  useEffect(() => {
    const timer = setTimeout(() => setDebounced(value), delay)
    return () => clearTimeout(timer)
  }, [value, delay])
  return debounced
}

export const PAGE_SIZES = [5, 10, 25, 50]

/** `?search=&page=&size=` in the URL, so lists can be shared and survive a refresh. */
export function useListParams(defaultSize = 10) {
  const [params, setParams] = useSearchParams()
  const size = Number(params.get('size'))

  const update = (changes: Record<string, string | number | null>, keepPage = false) =>
    setParams(
      (old) => {
        const next = new URLSearchParams(old)
        if (!keepPage) next.delete('page')
        for (const [key, value] of Object.entries(changes)) {
          if (value === null || value === '') next.delete(key)
          else next.set(key, String(value))
        }
        return next
      },
      { replace: true },
    )

  return {
    params,
    update,
    search: params.get('search') ?? '',
    page: Math.max(1, Math.floor(Number(params.get('page'))) || 1),
    size: PAGE_SIZES.includes(size) ? size : defaultSize,
    setPage: (page: number) => update({ page: page === 1 ? null : page }, true),
    setSize: (value: number) => update({ size: value }),
  }
}

export function useTitle(title: string | undefined) {
  useEffect(() => {
    document.title = title ? `${title} – Online Judge` : 'Online Judge'
  }, [title])
}

/** A callback that never changes but always runs the latest version of `handler`. */
export function useEvent<Args extends unknown[], Result>(handler: (...args: Args) => Result) {
  const latest = useRef(handler)
  useLayoutEffect(() => {
    latest.current = handler
  })
  return useCallback((...args: Args) => latest.current(...args), [])
}
