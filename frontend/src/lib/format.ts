export function formatMemory(kb: number | null): string {
  if (kb === null) return '–'
  return kb < 1024 ? `${kb} KB` : `${(kb / 1024).toFixed(1)} MB`
}

export function formatTime(ms: number | null): string {
  return ms === null ? '–' : `${ms} ms`
}

const localeOf = (language: string) => (language === 'vi' ? 'vi-VN' : 'en-GB')

export function formatDateTime(iso: string | null, language: string): string {
  if (!iso) return '–'
  return new Date(iso).toLocaleString(localeOf(language), {
    day: 'numeric',
    month: 'short',
    year: 'numeric',
    hour: '2-digit',
    minute: '2-digit',
  })
}

/** "31/12 13:14", for narrow tables. */
export function formatShortDateTime(iso: string, language: string): string {
  const date = new Date(iso)
  const day = date.toLocaleDateString(localeOf(language), { day: '2-digit', month: '2-digit' })
  const time = date.toLocaleTimeString(localeOf(language), { hour: '2-digit', minute: '2-digit' })
  return `${day.replace('-', '/')} ${time}`
}

export function formatNumber(value: number, language: string): string {
  return value.toLocaleString(localeOf(language))
}

export interface Duration {
  days: number
  clock: string
}

/** Whole days plus hh:mm:ss, so "14 days" isn't shown as 336 hours. */
export function splitDuration(ms: number): Duration {
  const total = Math.max(0, Math.floor(ms / 1000))
  const pad = (value: number) => String(value).padStart(2, '0')
  const clock = [Math.floor((total % 86400) / 3600), Math.floor((total % 3600) / 60), total % 60]
  return { days: Math.floor(total / 86400), clock: clock.map(pad).join(':') }
}

/** ISO → value of <input type="datetime-local"> in the browser's time zone. */
export function toLocalInput(iso: string | null): string {
  if (!iso) return ''
  const date = new Date(iso)
  return new Date(date.getTime() - date.getTimezoneOffset() * 60_000).toISOString().slice(0, 16)
}

export function fromLocalInput(value: string): string | null {
  return value ? new Date(value).toISOString() : null
}
