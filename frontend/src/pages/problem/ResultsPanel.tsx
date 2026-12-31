import {
  Box,
  ButtonBase,
  Stack,
  Table,
  TableBody,
  TableCell,
  TableContainer,
  TableHead,
  TableRow,
  Typography,
} from '@mui/material'
import { useQuery } from '@tanstack/react-query'
import { useState } from 'react'
import { useTranslation } from 'react-i18next'
import { Link } from 'react-router-dom'

import { problemStatsQuery, problemSubmissionsQuery } from '../../api/queries'
import type { ProblemSubmission, SubmissionStatus } from '../../api/types'
import { useUser } from '../../auth/AuthContext'
import { StatusBadge } from '../../components/badges'
import { Figures } from '../../components/Figures'
import { Pager, Sheet } from '../../components/lists'
import { Person } from '../../components/Person'
import { EmptyState, ErrorState, ListSkeleton } from '../../components/states'
import { TestsPassed } from '../../components/TestsPassed'
import { hasCode } from '../../lib/errors'
import { formatShortDateTime, formatMemory, formatNumber, formatTime } from '../../lib/format'
import { languageLabel } from '../../lib/languages'
import { statusColor, VERDICTS } from '../../lib/verdicts'

const PAGE_SIZE = 10

/** How the judged submissions ended, as one bar. Its legend filters the table below. */
function VerdictBar({
  counts,
  selected,
  onSelect,
}: {
  counts: Partial<Record<SubmissionStatus, number>>
  selected: SubmissionStatus | null
  onSelect: (status: SubmissionStatus | null) => void
}) {
  const { t } = useTranslation()
  const present = VERDICTS.filter((status) => counts[status])
  return (
    <Box>
      <Box aria-hidden="true" sx={{ display: 'flex', gap: '2px', height: 16, mb: 1.5 }}>
        {present.map((status) => (
          <Box
            key={status}
            sx={{
              flex: counts[status],
              minWidth: 6,
              bgcolor: statusColor(status),
              opacity: selected && selected !== status ? 0.3 : 1,
              transition: 'opacity .15s',
              '&:first-of-type': { borderRadius: '6px 0 0 6px' },
              '&:last-of-type': { borderRadius: '0 6px 6px 0' },
              '&:only-of-type': { borderRadius: '6px' },
            }}
          />
        ))}
      </Box>
      <Box
        role="group"
        aria-label={t('results.filter')}
        sx={{ display: 'flex', flexWrap: 'wrap', gap: 1 }}
      >
        {present.map((status) => (
          <ButtonBase
            key={status}
            aria-pressed={selected === status}
            onClick={() => onSelect(selected === status ? null : status)}
            sx={{
              borderRadius: 99,
              pr: 1.25,
              gap: 0.75,
              typography: 'body2',
              border: '2px solid',
              borderColor: selected === status ? statusColor(status) : 'transparent',
              '&:hover': { bgcolor: 'action.hover' },
            }}
          >
            <StatusBadge status={status} short />
            <strong className="tabular">{counts[status]}</strong>
          </ButtonBase>
        ))}
      </Box>
    </Box>
  )
}

function ResultRow({ item, mine }: { item: ProblemSubmission; mine: boolean }) {
  const { t, i18n } = useTranslation()
  return (
    <TableRow
      hover={item.can_open}
      sx={{
        position: 'relative',
        bgcolor: mine ? 'primary.light' : undefined,
        '&:last-child td': { border: 0 },
        '& td': { px: 1.25, py: 1.25 },
      }}
    >
      <TableCell sx={{ maxWidth: 160 }}>
        <Person
          username={item.username}
          fullName={item.full_name}
          note={languageLabel(item.language)}
        />
      </TableCell>
      <TableCell>
        {item.can_open ? (
          <Box
            component={Link}
            to={`/submissions/${item.id}`}
            aria-label={t('results.open', { id: item.id, result: t(`status.${item.status}`) })}
            sx={{
              textDecoration: 'none',
              '&::after': { content: '""', position: 'absolute', inset: 0 },
            }}
          >
            <StatusBadge status={item.status} short />
          </Box>
        ) : (
          <StatusBadge status={item.status} short />
        )}
      </TableCell>
      <TableCell>
        <TestsPassed item={item} />
      </TableCell>
      <TableCell align="right" className="tabular" sx={{ whiteSpace: 'nowrap' }}>
        <strong>{formatTime(item.time_ms)}</strong>
        <Typography variant="caption" component="div" color="text.secondary">
          {formatMemory(item.memory_kb)}
        </Typography>
      </TableCell>
      <TableCell sx={{ whiteSpace: 'nowrap', typography: 'caption', color: 'text.secondary' }}>
        {formatShortDateTime(item.created_at, i18n.language)}
      </TableCell>
    </TableRow>
  )
}

/** Who tried this problem: results, tests passed, running time. Never shows anyone's code. */
export function ResultsPanel({ contestId, problemId }: { contestId: number; problemId: number }) {
  const { t, i18n } = useTranslation()
  const user = useUser()
  const [status, setStatus] = useState<SubmissionStatus | null>(null)
  const [page, setPage] = useState(1)
  const stats = useQuery(problemStatsQuery(contestId, problemId))
  const list = useQuery(
    problemSubmissionsQuery(contestId, problemId, {
      page,
      size: PAGE_SIZE,
      status: status ?? undefined,
    }),
  )

  if (hasCode(stats.error, 'LEADERBOARD_HIDDEN')) {
    return <EmptyState title={t('results.hidden')}>{t('results.hiddenBody')}</EmptyState>
  }
  const error = stats.error ?? list.error
  if (error) {
    const retry = () => {
      void stats.refetch()
      void list.refetch()
    }
    return <ErrorState error={error} onRetry={retry} />
  }
  if (!stats.data || !list.data) {
    return (
      <Box sx={{ p: 3 }}>
        <ListSkeleton rows={6} />
      </Box>
    )
  }
  if (stats.data.submission_count === 0) {
    return <EmptyState title={t('results.empty')}>{t('results.emptyBody')}</EmptyState>
  }

  const { by_verdict: verdicts, fastest } = stats.data
  const judged = Object.values(verdicts).reduce((sum, count) => sum + count, 0)
  const accepted = judged > 0 ? Math.round(((verdicts.AC ?? 0) / judged) * 100) : 0
  const number = (value: number) => formatNumber(value, i18n.language)

  return (
    <Stack spacing={3.5} sx={{ p: { xs: 2, md: 3 } }}>
      <Figures
        small
        items={[
          { accent: 'green', value: number(stats.data.solved_count), label: t('results.solved') },
          { accent: 'blue', value: number(stats.data.attempted_count), label: t('results.tried') },
          {
            accent: 'purple',
            value: number(stats.data.submission_count),
            label: t('results.submissions'),
          },
          { accent: 'orange', value: `${accepted}%`, label: t('results.rate') },
        ]}
      />
      {fastest.length > 0 && (
        <Box component="section">
          <Typography variant="h3" component="h2" sx={{ mb: 1 }}>
            {t('results.fastest')}
          </Typography>
          <Box component="ol" sx={{ listStyle: 'none', m: 0, p: 0 }}>
            {fastest.map((row, index) => (
              <Stack
                component="li"
                direction="row"
                key={row.username}
                sx={{ alignItems: 'center', gap: 1.5, py: 0.75 }}
              >
                <Box
                  className="tabular"
                  sx={{
                    width: 28,
                    height: 28,
                    borderRadius: '9px',
                    display: 'grid',
                    placeItems: 'center',
                    fontWeight: 700,
                    bgcolor: index === 0 ? 'accent.yellow.soft' : 'action.hover',
                    color: index === 0 ? 'accent.yellow.main' : 'text.secondary',
                  }}
                >
                  {index + 1}
                </Box>
                <Box sx={{ flex: 1, minWidth: 0 }}>
                  <Person
                    username={row.username}
                    fullName={row.full_name}
                    note={languageLabel(row.language)}
                  />
                </Box>
                <Typography variant="body2" className="tabular">
                  <strong>{formatTime(row.time_ms)}</strong>
                </Typography>
              </Stack>
            ))}
          </Box>
        </Box>
      )}
      <Box component="section">
        <Typography variant="h3" component="h2" sx={{ mb: 1.5 }}>
          {t('results.all')}
        </Typography>
        {judged > 0 && (
          <VerdictBar
            counts={verdicts}
            selected={status}
            onSelect={(next) => {
              setStatus(next)
              setPage(1)
            }}
          />
        )}
        <Box sx={{ mt: 2, opacity: list.isPlaceholderData ? 0.6 : 1 }}>
          <Sheet flush>
            <TableContainer>
              <Table size="small">
                <TableHead>
                  <TableRow sx={{ '& th': { px: 1.25 } }}>
                    <TableCell>{t('results.who')}</TableCell>
                    <TableCell>{t('submission.result')}</TableCell>
                    <TableCell>{t('submission.tests')}</TableCell>
                    <TableCell align="right">{t('submission.time')}</TableCell>
                    <TableCell>{t('submission.submittedAt')}</TableCell>
                  </TableRow>
                </TableHead>
                <TableBody>
                  {list.data.items.map((item) => (
                    <ResultRow key={item.id} item={item} mine={item.username === user.username} />
                  ))}
                </TableBody>
              </Table>
            </TableContainer>
          </Sheet>
          <Pager page={page} size={PAGE_SIZE} total={list.data.total} onPage={setPage} />
        </Box>
      </Box>
    </Stack>
  )
}
