import EmojiEventsRounded from '@mui/icons-material/EmojiEventsRounded'
import ChevronRightRounded from '@mui/icons-material/ChevronRightRounded'
import { Box, Button, Stack, Typography } from '@mui/material'
import { useQuery, useQueryClient } from '@tanstack/react-query'
import { useTranslation } from 'react-i18next'
import { Link } from 'react-router-dom'

import { contestQuery, contestsQuery } from '../api/queries'
import type { ContestListItem } from '../api/types'
import { useUser } from '../auth/AuthContext'
import { ContestStatusBadge } from '../components/badges'
import { Countdown } from '../components/Countdown'
import { PageHeader, Pager } from '../components/lists'
import { EmptyState, ErrorState, ListSkeleton } from '../components/states'
import { accentFor } from '../lib/accents'
import { formatDateTime } from '../lib/format'
import { useListParams, useTitle } from '../lib/hooks'

export function ContestRow({
  contest,
  receivedAt,
}: {
  contest: ContestListItem
  receivedAt: number
}) {
  const { t, i18n } = useTranslation()
  const client = useQueryClient()
  const { start_time, end_time } = contest
  return (
    <Box
      component={Link}
      to={`/contests/${contest.id}`}
      onMouseEnter={() =>
        void client.prefetchQuery({ ...contestQuery(contest.id), staleTime: 10_000 })
      }
      sx={{
        display: 'grid',
        gridTemplateColumns: { xs: '1fr auto', md: 'minmax(0, 1fr) 250px 100px 24px' },
        alignItems: 'center',
        columnGap: 3,
        rowGap: 1,
        px: { xs: 2, sm: 3 },
        py: 2.25,
        bgcolor: 'background.paper',
        border: '1px solid',
        borderColor: 'divider',
        borderRadius: 2,
        color: 'text.primary',
        textDecoration: 'none',
        transition: 'border-color .15s, background-color .15s',
        '&:hover': { borderColor: 'primary.main' },
        '& .chevron': { transition: 'translate .2s' },
        '&:hover .chevron': { translate: '4px 0' },
      }}
    >
      <Box sx={{ minWidth: 0, display: 'flex', alignItems: 'center', gap: 2 }}>
        <Box
          aria-hidden="true"
          sx={{
            width: 46,
            height: 46,
            flexShrink: 0,
            borderRadius: '13px',
            display: 'grid',
            placeItems: 'center',
            color: '#fff',
            bgcolor: `accent.${accentFor(contest.code)}.solid`,
          }}
        >
          <EmojiEventsRounded />
        </Box>
        <Box sx={{ minWidth: 0 }}>
          <Typography variant="h3" component="h2">
            {contest.title}
          </Typography>
          <Typography variant="body2" color="text.secondary" sx={{ mt: 0.5 }}>
            {t('contests.problemCount', { count: contest.problem_count })}
            {(start_time || end_time) &&
              `, ${formatDateTime(start_time, i18n.language)} – ${formatDateTime(end_time, i18n.language)}`}
          </Typography>
        </Box>
      </Box>
      <Typography
        variant="body2"
        color="text.secondary"
        sx={{ gridRow: { xs: 2, md: 'auto' }, gridColumn: { xs: '1 / -1', md: 'auto' } }}
      >
        {contest.status !== 'ended' && <Countdown contest={contest} receivedAt={receivedAt} />}
      </Typography>
      <Box
        sx={{
          justifySelf: 'end',
          gridRow: { xs: 1, md: 'auto' },
          gridColumn: { xs: 2, md: 'auto' },
        }}
      >
        <ContestStatusBadge status={contest.status} />
      </Box>
      <ChevronRightRounded className="chevron" sx={{ display: { xs: 'none', md: 'block' } }} />
    </Box>
  )
}

export function ContestsPage() {
  const { t } = useTranslation()
  const { role } = useUser()
  const { page, size, setPage, setSize } = useListParams(10)
  const contests = useQuery(contestsQuery({ page, size }))
  useTitle(t('nav.contests'))
  return (
    <>
      <PageHeader
        accent="orange"
        title={t('nav.contests')}
        actions={
          role === 'admin' && (
            <Button component={Link} to="/admin/contests" variant="outlined">
              {t('contests.manage')}
            </Button>
          )
        }
      />
      {contests.isPending && <ListSkeleton rows={4} height={84} />}
      {contests.isError && (
        <ErrorState error={contests.error} onRetry={() => void contests.refetch()} />
      )}
      {contests.data?.total === 0 && (
        <EmptyState title={t('contests.empty')}>{t('contests.emptyBody')}</EmptyState>
      )}
      {contests.data && (
        <>
          <Stack
            spacing={1.5}
            sx={{ opacity: contests.isPlaceholderData ? 0.6 : 1, transition: 'opacity .15s' }}
          >
            {contests.data.items.map((contest) => (
              <ContestRow key={contest.id} contest={contest} receivedAt={contests.dataUpdatedAt} />
            ))}
          </Stack>
          <Pager
            page={page}
            size={size}
            total={contests.data.total}
            onPage={setPage}
            onSize={setSize}
          />
        </>
      )}
    </>
  )
}
