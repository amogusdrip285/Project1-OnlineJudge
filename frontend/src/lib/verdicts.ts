import type { SubmissionStatus } from '../api/types'
import type { AccentName } from '../theme/palette'

/** Results a judged submission can have, best first. */
export const VERDICTS = ['AC', 'PARTIAL', 'WA', 'TLE', 'MLE', 'RE', 'CE', 'SE'] as const

/** Every result has its own colour; it always comes with an icon and a name. */
export const STATUS_ACCENTS: Record<SubmissionStatus, AccentName | null> = {
  PENDING: 'blue',
  JUDGING: 'blue',
  AC: 'green',
  PARTIAL: 'yellow',
  WA: 'red',
  TLE: 'orange',
  MLE: 'purple',
  RE: 'pink',
  CE: 'teal',
  SE: null,
}

export function statusColor(status: SubmissionStatus) {
  const accent = STATUS_ACCENTS[status]
  return accent ? `accent.${accent}.main` : 'text.secondary'
}
