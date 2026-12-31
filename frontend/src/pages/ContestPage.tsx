import SettingsOutlined from '@mui/icons-material/SettingsOutlined'
import { Box, Button, Skeleton, Stack, Tab, Tabs, Typography } from '@mui/material'
import { useQuery, useQueryClient } from '@tanstack/react-query'
import { useCallback } from 'react'
import { useTranslation } from 'react-i18next'
import { Link, useParams, useSearchParams } from 'react-router-dom'

import { contestQuery, rackQuery } from '../api/queries'
import { useUser } from '../auth/AuthContext'
import { BalloonRack } from '../components/BalloonRack'
import { ContestStatusBadge } from '../components/badges'
import { Countdown } from '../components/Countdown'
import { Markdown } from '../components/Markdown'
import { EmptyState, ErrorState } from '../components/states'
import { isNotFound } from '../lib/errors'
import { formatDateTime, formatNumber } from '../lib/format'
import { useTitle } from '../lib/hooks'
import { Announcements } from './contest/Announcements'
import { LeaderboardTab } from './contest/LeaderboardTab'
import { ProblemsTab } from './contest/ProblemsTab'
import { SubmissionsTab } from './contest/SubmissionsTab'
import { NotFoundPage } from './NotFoundPage'

export function ContestPage() {
  const { t, i18n } = useTranslation()
  const contestId = Number(useParams().contestId)
  const client = useQueryClient()
  const { role } = useUser()
  const [params, setParams] = useSearchParams()
  const contest = useQuery({ ...contestQuery(contestId), enabled: contestId > 0 })
  const locked = contest.data?.status === 'upcoming' && role !== 'admin'
  const rack = useQuery({ ...rackQuery(contestId), enabled: contest.isSuccess && !locked })
  useTitle(contest.data?.title)

  const onElapsed = useCallback(() => {
    void client.invalidateQueries({ queryKey: ['contest', contestId] })
    void client.invalidateQueries({ queryKey: ['contests'] })
  }, [client, contestId])

  if (!(contestId > 0) || isNotFound(contest.error)) return <NotFoundPage />
  if (contest.isError)
    return <ErrorState error={contest.error} onRetry={() => void contest.refetch()} />
  if (contest.isPending) return <Skeleton variant="rounded" height={280} />

  const { data } = contest
  const tabs = [
    'problems',
    'submissions',
    ...(data.show_leaderboard || role === 'admin' ? ['leaderboard'] : []),
  ]
  const requested = params.get('tab')
  const tab = requested && tabs.includes(requested) ? requested : 'problems'

  return (
    <>
      <Box
        component="section"
        sx={{
          bgcolor: 'sky.main',
          borderRadius: '20px',
          p: { xs: 2, sm: 3 },
          pb: { xs: 2.5, sm: 3 },
        }}
      >
        <Stack
          direction={{ xs: 'column', md: 'row' }}
          sx={{ justifyContent: 'space-between', gap: 2 }}
        >
          <Box sx={{ minWidth: 0 }}>
            <Typography variant="h1">{data.title}</Typography>
            <Stack
              direction="row"
              sx={{
                mt: 1.25,
                gap: 1.5,
                alignItems: 'center',
                flexWrap: 'wrap',
                typography: 'body2',
              }}
            >
              <ContestStatusBadge status={data.status} />
              <Countdown contest={data} receivedAt={contest.dataUpdatedAt} onElapsed={onElapsed} />
            </Stack>
          </Box>
          <Stack direction="row" sx={{ gap: 1.5, flexShrink: 0, alignItems: 'flex-start' }}>
            <Announcements key={contestId} contestId={contestId} />
            {role === 'admin' && (
              <Button
                component={Link}
                to={`/admin/contests/${contestId}`}
                variant="outlined"
                color="inherit"
                startIcon={<SettingsOutlined />}
              >
                {t('contests.manageOne')}
              </Button>
            )}
          </Stack>
        </Stack>
        {data.description && (
          <Box sx={{ mt: 2 }}>
            <Markdown>{data.description}</Markdown>
          </Box>
        )}
        {rack.data && rack.data.total > 0 && (
          <>
            <Typography sx={{ mt: 2.5, mb: 1 }}>
              <Box component="strong" sx={{ typography: 'h2' }}>
                {formatNumber(rack.data.total_points_earned, i18n.language)}
              </Box>{' '}
              {t('points.ofMax', { max: formatNumber(rack.data.total_max_points, i18n.language) })}
            </Typography>
            <BalloonRack
              problems={rack.data.items}
              linkTo={(p) => `/contests/${contestId}/problems/${p.id}`}
            />
          </>
        )}
        {rack.isPending && !locked && <Skeleton variant="rounded" height={190} sx={{ mt: 2 }} />}
      </Box>

      {locked ? (
        <EmptyState title={t('contests.locked')}>
          {t('contests.lockedBody', { time: formatDateTime(data.start_time, i18n.language) })}
        </EmptyState>
      ) : (
        <>
          <Tabs
            value={tab}
            onChange={(_, value: string) => setParams(value === 'problems' ? {} : { tab: value })}
            variant="scrollable"
            allowScrollButtonsMobile
            sx={{ mt: 2, mb: 2.5, borderBottom: '1px solid', borderColor: 'divider' }}
          >
            {tabs.map((name) => (
              <Tab
                key={name}
                value={name}
                label={t(`tabs.${name}`)}
                id={`tab-${name}`}
                aria-controls="contest-panel"
              />
            ))}
          </Tabs>
          <Box role="tabpanel" id="contest-panel" aria-labelledby={`tab-${tab}`}>
            {tab === 'problems' && <ProblemsTab contestId={contestId} />}
            {tab === 'submissions' && <SubmissionsTab contestId={contestId} />}
            {tab === 'leaderboard' && <LeaderboardTab contestId={contestId} />}
          </Box>
        </>
      )}
    </>
  )
}
