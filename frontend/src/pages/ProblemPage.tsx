import ArrowBackRounded from '@mui/icons-material/ArrowBackRounded'
import ChevronLeftRounded from '@mui/icons-material/ChevronLeftRounded'
import ChevronRightRounded from '@mui/icons-material/ChevronRightRounded'
import {
  Box,
  Button,
  IconButton,
  Skeleton,
  Stack,
  Tab,
  Tabs,
  Tooltip,
  Typography,
  useMediaQuery,
  useTheme,
} from '@mui/material'
import { useQuery } from '@tanstack/react-query'
import { useState } from 'react'
import { useTranslation } from 'react-i18next'
import { Link, useLocation, useParams, useSearchParams } from 'react-router-dom'

import { contestQuery, problemQuery, rackQuery, roadmapQuery } from '../api/queries'
import { useUser } from '../auth/AuthContext'
import { Countdown } from '../components/Countdown'
import { SplitPane } from '../components/SplitPane'
import { EmptyState, ErrorState } from '../components/states'
import { hasCode, isNotFound } from '../lib/errors'
import { useTitle } from '../lib/hooks'
import { useLocalized } from '../lib/localized'
import { FROM_ROADMAP, isFromRoadmap, PRACTICE_CODE, problemsOf } from '../lib/roadmap'
import { NotFoundPage } from './NotFoundPage'
import { ResultsPanel } from './problem/ResultsPanel'
import { Statement } from './problem/Statement'
import { Workspace } from './problem/Workspace'

type View = 'statement' | 'results' | 'code'

export function ProblemPage() {
  const { t } = useTranslation()
  const { pick } = useLocalized()
  const params = useParams()
  const contestId = Number(params.contestId)
  const problemId = Number(params.problemId)
  const valid = contestId > 0 && problemId > 0
  const { role } = useUser()
  const theme = useTheme()
  const wide = useMediaQuery(theme.breakpoints.up('md'))
  const [view, setView] = useState<View>(
    useSearchParams()[0].get('tab') === 'results' ? 'results' : 'statement',
  )

  const contest = useQuery({ ...contestQuery(contestId), enabled: valid })
  const problem = useQuery({ ...problemQuery(contestId, problemId), enabled: valid })
  const practice = contest.data?.code === PRACTICE_CODE
  const siblings = useQuery({ ...rackQuery(contestId), enabled: contest.isSuccess && !practice })
  const guided = isFromRoadmap(useLocation().state) && practice
  const roadmap = useQuery({ ...roadmapQuery, enabled: guided })
  useTitle(problem.data && pick(problem.data.title, problem.data.title_vi))

  if (!valid || isNotFound(problem.error)) return <NotFoundPage />
  if (hasCode(problem.error, 'CONTEST_NOT_STARTED')) {
    return (
      <EmptyState
        title={t('contests.locked')}
        action={
          <Button component={Link} to={`/contests/${contestId}`} variant="contained">
            {t('problem.backToContest')}
          </Button>
        }
      />
    )
  }
  if (problem.isError)
    return <ErrorState error={problem.error} onRetry={() => void problem.refetch()} />

  const list = guided ? problemsOf(roadmap.data?.levels ?? []) : (siblings.data?.items ?? [])
  const back = guided
    ? { to: '/roadmap', label: t('nav.roadmap') }
    : practice
      ? { to: '/practice', label: t('nav.practice') }
      : { to: `/contests/${contestId}`, label: contest.data?.title ?? t('problem.backToContest') }
  const index = list.findIndex((item) => item.id === problemId)
  const steps = [
    {
      problem: index > 0 ? list[index - 1] : undefined,
      label: t('problem.previous'),
      icon: <ChevronLeftRounded />,
    },
    {
      problem: index >= 0 ? list[index + 1] : undefined,
      label: t('problem.next'),
      icon: <ChevronRightRounded />,
    },
  ]
  const statement = problem.data ? (
    <Statement problem={problem.data} />
  ) : (
    <Stack spacing={2} sx={{ p: 3 }}>
      <Skeleton variant="rounded" height={56} />
      <Skeleton variant="rounded" height={240} />
    </Stack>
  )
  // On a wide screen the code is always next to the reading side.
  const reading = view === 'results' ? 'results' : 'statement'
  const tabs = (
    <Tabs
      value={wide ? reading : view}
      onChange={(_, value: View) => setView(value)}
      variant={wide ? 'standard' : 'fullWidth'}
      sx={{ px: { md: 2 }, borderBottom: '1px solid', borderColor: 'divider' }}
    >
      <Tab value="statement" label={t('problem.statementTab')} />
      <Tab value="results" label={t('problem.resultsTab')} />
      {!wide && <Tab value="code" label={t('problem.codeTab')} />}
    </Tabs>
  )
  const readingSide =
    reading === 'results' ? (
      <>
        <h1 className="visually-hidden">
          {problem.data && pick(problem.data.title, problem.data.title_vi)}
        </h1>
        <ResultsPanel key={problemId} contestId={contestId} problemId={problemId} />
      </>
    ) : (
      statement
    )
  const workspace = problem.data && (
    <Workspace
      key={problem.data.id}
      contestId={contestId}
      problem={problem.data}
      closed={contest.data?.status === 'ended' && role !== 'admin'}
    />
  )

  return (
    <Box sx={{ height: 'calc(100dvh - 60px)', display: 'flex', flexDirection: 'column' }}>
      <Stack
        direction="row"
        sx={{
          alignItems: 'center',
          gap: 1,
          px: { xs: 1, md: 2 },
          minHeight: 46,
          bgcolor: 'sky.main',
        }}
      >
        <Button
          component={Link}
          to={back.to}
          color="inherit"
          startIcon={<ArrowBackRounded />}
          sx={{ minWidth: 0 }}
        >
          <Box
            component="span"
            sx={{ overflow: 'hidden', textOverflow: 'ellipsis', whiteSpace: 'nowrap' }}
          >
            {back.label}
          </Box>
        </Button>
        <Box sx={{ flex: 1 }} />
        {contest.data && !practice && (
          <Typography variant="body2" noWrap sx={{ display: { xs: 'none', sm: 'block' } }}>
            <Countdown
              contest={contest.data}
              receivedAt={contest.dataUpdatedAt}
              onElapsed={() => void contest.refetch()}
            />
          </Typography>
        )}
        {(guided || !practice) &&
          steps.map((step) => (
            <Tooltip
              key={step.label}
              title={
                step.problem
                  ? `${step.label}: ${pick(step.problem.title, step.problem.title_vi)}`
                  : ''
              }
            >
              <span>
                {step.problem ? (
                  <IconButton
                    component={Link}
                    to={`/contests/${contestId}/problems/${step.problem.id}`}
                    state={guided ? FROM_ROADMAP : undefined}
                    aria-label={step.label}
                    color="inherit"
                  >
                    {step.icon}
                  </IconButton>
                ) : (
                  <IconButton disabled aria-label={step.label}>
                    {step.icon}
                  </IconButton>
                )}
              </span>
            </Tooltip>
          ))}
      </Stack>
      <Box sx={{ flex: 1, minHeight: 0 }}>
        {wide ? (
          <SplitPane
            storageKey="oj_split"
            label={t('problem.resize')}
            left={
              <Box sx={{ bgcolor: 'background.paper', minHeight: '100%' }}>
                {tabs}
                {readingSide}
              </Box>
            }
            right={workspace}
          />
        ) : (
          <Box
            sx={{
              height: '100%',
              display: 'flex',
              flexDirection: 'column',
              bgcolor: 'background.paper',
            }}
          >
            {tabs}
            <Box hidden={view === 'code'} sx={{ flex: 1, overflow: 'auto', minHeight: 0 }}>
              {view !== 'code' && readingSide}
            </Box>
            {/* Stays mounted, so a running submission isn't lost while reading. */}
            <Box
              sx={{
                flex: 1,
                minHeight: 0,
                overflow: 'auto',
                display: view === 'code' ? 'block' : 'none',
              }}
            >
              {workspace}
            </Box>
          </Box>
        )}
      </Box>
    </Box>
  )
}
