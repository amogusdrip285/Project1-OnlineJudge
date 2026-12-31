import i18n from '../i18n'

import { ApiError } from '../api/client'

/** The API answers in English; known codes are translated here (F14). */
export function errorText(error: unknown): string {
  if (!(error instanceof ApiError)) return i18n.t('errors.UNKNOWN')
  if (error.code === 'RATE_LIMITED') {
    return i18n.t('errors.RATE_LIMITED', { seconds: retrySeconds(error) })
  }
  // These messages say exactly what is wrong with the input, so they are shown as they are.
  if (error.code === 'VALIDATION_ERROR' || error.code === 'CONFLICT') return error.message
  const key = `errors.${error.code}`
  return i18n.exists(key) ? i18n.t(key) : error.message || i18n.t('errors.UNKNOWN')
}

/** "Please wait 4 s before submitting again" → 4. */
export function retrySeconds(error: unknown): number {
  if (!(error instanceof ApiError) || error.code !== 'RATE_LIMITED') return 0
  return Number(/(\d+) s\b/.exec(error.message)?.[1] ?? 5)
}

export const isNotFound = (error: unknown) => error instanceof ApiError && error.status === 404
export const hasCode = (error: unknown, code: string) =>
  error instanceof ApiError && error.code === code
