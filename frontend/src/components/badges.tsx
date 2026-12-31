import BugReportOutlined from '@mui/icons-material/BugReportOutlined'
import CheckRounded from '@mui/icons-material/CheckRounded'
import CloseRounded from '@mui/icons-material/CloseRounded'
import CodeOffRounded from '@mui/icons-material/CodeOffRounded'
import ContrastRounded from '@mui/icons-material/ContrastRounded'
import HourglassEmptyRounded from '@mui/icons-material/HourglassEmptyRounded'
import MemoryRounded from '@mui/icons-material/MemoryRounded'
import ReportProblemOutlined from '@mui/icons-material/ReportProblemOutlined'
import TimerOutlined from '@mui/icons-material/TimerOutlined'
import { Box, Tooltip } from '@mui/material'
import type { ReactNode } from 'react'
import { useTranslation } from 'react-i18next'

import type { ContestStatus, Level, SubmissionStatus } from '../api/types'
import { accentFor } from '../lib/accents'
import { STATUS_ACCENTS } from '../lib/verdicts'
import type { AccentName } from '../theme/palette'

const NEUTRAL = { color: 'text.secondary', bgcolor: 'action.hover' }
const tint = (accent: AccentName | null) =>
  accent ? { color: `accent.${accent}.main`, bgcolor: `accent.${accent}.soft` } : NEUTRAL

const STATUS_ICONS: Record<SubmissionStatus, ReactNode> = {
  PENDING: <HourglassEmptyRounded />,
  JUDGING: <HourglassEmptyRounded />,
  AC: <CheckRounded />,
  PARTIAL: <ContrastRounded />,
  WA: <CloseRounded />,
  TLE: <TimerOutlined />,
  MLE: <MemoryRounded />,
  RE: <BugReportOutlined />,
  CE: <CodeOffRounded />,
  SE: <ReportProblemOutlined />,
}

const pill = {
  display: 'inline-flex',
  alignItems: 'center',
  gap: 0.75,
  px: 1.25,
  py: 0.25,
  borderRadius: 99,
  fontWeight: 600,
  fontSize: '0.8125rem',
  lineHeight: 1.6,
  whiteSpace: 'nowrap',
} as const

interface StatusBadgeProps {
  status: SubmissionStatus
  large?: boolean
  /** Shows AC, WA, TLE… and keeps the full name for screen readers and the tooltip. */
  short?: boolean
}

export function StatusBadge({ status, large, short }: StatusBadgeProps) {
  const { t } = useTranslation()
  const icon = STATUS_ICONS[status]
  const name = t(`status.${status}`)
  const code = short && !['PENDING', 'JUDGING'].includes(status)
  return (
    <Box
      component="span"
      title={code ? name : undefined}
      sx={{
        ...pill,
        ...tint(STATUS_ACCENTS[status]),
        ...(large && { typography: 'h2', fontSize: '1.375rem', px: 2, py: 0.75 }),
        '& svg': { fontSize: large ? 28 : 17 },
      }}
    >
      {icon}
      {code ? (
        <>
          <span aria-hidden="true">{status === 'PARTIAL' ? t('status.partialShort') : status}</span>
          <span className="visually-hidden">{name}</span>
        </>
      ) : (
        name
      )}
    </Box>
  )
}

const LEVELS: Record<Level, { count: number; accent: AccentName }> = {
  easy: { count: 1, accent: 'green' },
  medium: { count: 2, accent: 'orange' },
  hard: { count: 3, accent: 'red' },
}

export function LevelBadge({ level }: { level: Level }) {
  const { t } = useTranslation()
  const { count, accent } = LEVELS[level]
  return (
    <Box
      component="span"
      sx={{
        ...pill,
        ...tint(accent),
      }}
    >
      <Box component="span" aria-hidden="true" sx={{ display: 'inline-flex', gap: '3px' }}>
        {[1, 2, 3].map((dot) => (
          <Box
            component="span"
            key={dot}
            sx={{
              width: 7,
              height: 7,
              borderRadius: '50%',
              bgcolor: 'currentColor',
              opacity: dot <= count ? 1 : 0.22,
            }}
          />
        ))}
      </Box>
      {t(`level.${level}`)}
    </Box>
  )
}

const CONTEST_ACCENTS: Record<ContestStatus, AccentName | null> = {
  running: 'green',
  upcoming: 'blue',
  ended: null,
}

export function ContestStatusBadge({ status }: { status: ContestStatus }) {
  const { t } = useTranslation()
  return (
    <Box
      component="span"
      sx={{
        ...pill,
        ...tint(CONTEST_ACCENTS[status]),
        ...(CONTEST_ACCENTS[status] === null && { bgcolor: 'divider', color: 'text.primary' }),
      }}
    >
      {t(`contestStatus.${status}`)}
    </Box>
  )
}

/** A topic. `name` picks the colour, so it stays the same in both languages. */
export function Tag({ name, children }: { name: string; children: ReactNode }) {
  return (
    <Box
      component="span"
      sx={{ ...tint(accentFor(name)), px: 1, py: 0.25, borderRadius: 1, typography: 'caption' }}
    >
      {children}
    </Box>
  )
}

export function SolvedMark() {
  const { t } = useTranslation()
  return (
    <Tooltip title={t('problems.complete')}>
      <CheckRounded color="success" aria-label={t('problems.complete')} sx={{ display: 'block' }} />
    </Tooltip>
  )
}
