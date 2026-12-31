import { Box } from '@mui/material'
import { useEffect } from 'react'
import { useTranslation } from 'react-i18next'

import type { ContestStatus } from '../api/types'
import { splitDuration } from '../lib/format'
import { useServerNow } from '../lib/hooks'

const URGENT_MS = 10 * 60 * 1000

interface CountdownProps {
  contest: {
    status: ContestStatus
    start_time: string | null
    end_time: string | null
    server_time: string
  }
  receivedAt: number
  onElapsed?: () => void
}

export function Countdown({ contest, receivedAt, onElapsed }: CountdownProps) {
  const { t } = useTranslation()
  const now = useServerNow(contest.server_time, receivedAt)
  const { status } = contest
  const target =
    status === 'upcoming' ? contest.start_time : status === 'running' ? contest.end_time : null
  const left = target ? Date.parse(target) - now : null
  // The API compares with ">" on whole requests: ask a second later, when the status has changed.
  const elapsed = left !== null && left <= -1000

  useEffect(() => {
    if (elapsed) onElapsed?.()
  }, [elapsed, onElapsed])

  if (status === 'ended') return <span>{t('countdown.ended')}</span>
  if (left === null) return <span>{t('countdown.noLimit')}</span>

  const { days, clock } = splitDuration(left)
  const urgent = status === 'running' && left <= URGENT_MS
  return (
    <Box component="span" role="timer" sx={{ color: urgent ? 'error.main' : 'inherit' }}>
      {t(status === 'upcoming' ? 'countdown.startsIn' : 'countdown.endsIn')}{' '}
      <Box component="span" className="tabular" sx={{ fontWeight: 700, whiteSpace: 'nowrap' }}>
        {days > 0 && `${t('countdown.days', { count: days })} `}
        {clock}
      </Box>
    </Box>
  )
}
