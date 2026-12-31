import { Box, Button, Skeleton, Stack, Typography } from '@mui/material'
import { useQuery } from '@tanstack/react-query'
import { useTranslation } from 'react-i18next'
import { Link } from 'react-router-dom'

import { contestsQuery, rackQuery, roadmapQuery, statsQuery } from '../api/queries'
import type { ContestListItem, UserStats } from '../api/types'
import { useUser } from '../auth/AuthContext'
import { BalloonRack } from '../components/BalloonRack'
import { Countdown } from '../components/Countdown'
import { Figures, type Figure } from '../components/Figures'
import { PageHeader } from '../components/lists'
import { EmptyState, ErrorState, ListSkeleton } from '../components/states'
import { TopicList } from '../components/TopicList'
import { ContestRow } from './ContestsPage'
import { formatNumber } from '../lib/format'
import { useTitle } from '../lib/hooks'
import { topicsOf } from '../lib/roadmap'

const SUGGESTIONS = 3

function RunningContest({ contest, receivedAt }: { contest: ContestListItem; receivedAt: number }) {
  const { t, i18n } = useTranslation()
  const { data } = useQuery(rackQuery(contest.id))
  return (
    <Box
      component="section"
      sx={{ bgcolor: 'sky.main', borderRadius: '20px', p: { xs: 2, sm: 3 } }}
    >
      <Stack
        direction={{ xs: 'column', sm: 'row' }}
        sx={{ justifyContent: 'space-between', gap: 2, mb: 1 }}
      >
        <Box sx={{ minWidth: 0 }}>
          <Typography variant="h2">{contest.title}</Typography>
          <Typography variant="body2" sx={{ mt: 0.5 }}>
            <Countdown contest={contest} receivedAt={receivedAt} />
          </Typography>
        </Box>
        <Stack direction="row" sx={{ alignItems: 'center', gap: 2.5, flexShrink: 0 }}>
          {data && (
            <Typography variant="body2">
              {t('points.earnedOfMax', {
                earned: formatNumber(data.total_points_earned, i18n.language),
                max: formatNumber(data.total_max_points, i18n.language),
              })}
            </Typography>
          )}
          <Button component={Link} to={`/contests/${contest.id}`} variant="contained">
            {t('home.openContest')}
          </Button>
        </Stack>
      </Stack>
      {data ? (
        <BalloonRack
          problems={data.items}
          linkTo={(p) => `/contests/${contest.id}/problems/${p.id}`}
        />
      ) : (
        <Skeleton variant="rounded" height={140} />
      )}
    </Box>
  )
}

function RoadmapNext() {
  const { t } = useTranslation()
  const { data } = useQuery(roadmapQuery)
  const open = (data?.levels ?? [])
    .flatMap((level) => topicsOf(level).map((topic) => ({ topic, levelPosition: level.position })))
    .filter(({ topic }) => topic.problems.some((problem) => !problem.is_complete))
    .slice(0, SUGGESTIONS)
  if (open.length === 0 || !data?.contest_id) return null
  return (
    <Box component="section" sx={{ mt: 5 }}>
      <Stack
        direction="row"
        sx={{ justifyContent: 'space-between', alignItems: 'center', gap: 2, mb: 1.5 }}
      >
        <Typography variant="h2">{t('home.roadmapNext')}</Typography>
        <Button component={Link} to="/roadmap">
          {t('home.openRoadmap')}
        </Button>
      </Stack>
      <TopicList heading="h3" topics={open} contestId={data.contest_id} />
    </Box>
  )
}

export function HomePage() {
  const { t, i18n } = useTranslation()
  const user = useUser()
  const contests = useQuery(contestsQuery({ page: 1, size: 50 }))
  const stats = useQuery(statsQuery)
  useTitle(t('nav.home'))

  const figuresOf = (data: UserStats): Figure[] => {
    const number = (value: number) => formatNumber(value, i18n.language)
    const judged = Object.values(data.by_verdict).reduce((sum, count) => sum + count, 0)
    const accepted = judged > 0 ? (data.by_verdict.AC ?? 0) / judged : 0
    return [
      { accent: 'green', value: number(data.solved_count), label: t('home.solved') },
      { accent: 'purple', value: number(data.submission_count), label: t('home.submissions') },
      { accent: 'orange', value: `${Math.round(accepted * 100)}%`, label: t('results.rate') },
      { accent: 'pink', value: number(data.activity.length), label: t('home.activeDays') },
    ]
  }

  const running = contests.data?.items.filter((contest) => contest.status === 'running') ?? []
  const upcoming = contests.data?.items.filter((contest) => contest.status === 'upcoming') ?? []

  return (
    <>
      <PageHeader
        accent="blue"
        title={t('home.greeting', { name: user.full_name })}
        description={
          stats.data && t(stats.data.submission_count > 0 ? 'home.welcomeBack' : 'home.firstSteps')
        }
      />
      {stats.data && stats.data.submission_count > 0 && (
        <Box sx={{ mb: 3 }}>
          <Figures items={figuresOf(stats.data)} />
        </Box>
      )}
      {contests.isPending && <ListSkeleton rows={2} height={220} />}
      {contests.isError && (
        <ErrorState error={contests.error} onRetry={() => void contests.refetch()} />
      )}
      {contests.data && running.length === 0 && (
        <EmptyState
          title={t('home.noneRunning')}
          action={
            <Button component={Link} to="/practice" variant="contained">
              {t('home.goPractice')}
            </Button>
          }
        >
          {t('home.noneRunningBody')}
        </EmptyState>
      )}
      <Stack spacing={3}>
        {running.map((contest) => (
          <RunningContest key={contest.id} contest={contest} receivedAt={contests.dataUpdatedAt} />
        ))}
      </Stack>
      {upcoming.length > 0 && (
        <Box component="section" sx={{ mt: 5 }}>
          <Typography variant="h2" sx={{ mb: 1.5 }}>
            {t('home.upcoming')}
          </Typography>
          <Stack spacing={1.5}>
            {upcoming.map((contest) => (
              <ContestRow key={contest.id} contest={contest} receivedAt={contests.dataUpdatedAt} />
            ))}
          </Stack>
        </Box>
      )}
      <RoadmapNext />
    </>
  )
}
