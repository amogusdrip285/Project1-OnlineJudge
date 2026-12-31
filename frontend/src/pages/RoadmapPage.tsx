import { Box, Button, Skeleton, Stack, Typography } from '@mui/material'
import { useQuery } from '@tanstack/react-query'
import { useEffect, useRef } from 'react'
import { useTranslation } from 'react-i18next'
import { Link, useSearchParams } from 'react-router-dom'

import { roadmapQuery } from '../api/queries'
import type { RoadmapLevel } from '../api/types'
import { Balloon } from '../components/Balloon'
import { Cover } from '../components/Cover'
import { PageHeader } from '../components/lists'
import { EmptyState, ErrorState, ListSkeleton } from '../components/states'
import { TopicList } from '../components/TopicList'
import { levelAccent } from '../lib/accents'
import { useTitle } from '../lib/hooks'
import { useLocalized } from '../lib/localized'
import { countSolved, currentLevel, FROM_ROADMAP, problemsOf } from '../lib/roadmap'

const RISE = 56
const BALLOON = 54
const TETHER = 12

/** The levels as balloons: one rises and fills as its problems are solved. */
function LevelPicker({ levels, selected }: { levels: RoadmapLevel[]; selected: RoadmapLevel }) {
  const { t } = useTranslation()
  const { pick } = useLocalized()
  const strip = useRef<HTMLElement>(null)
  // On a phone only a few levels fit: bring the selected one to the middle.
  useEffect(() => {
    const active = strip.current?.querySelector<HTMLElement>('[aria-current]')
    if (!strip.current || !active) return
    const { left, width } = active.getBoundingClientRect()
    const box = strip.current.getBoundingClientRect()
    strip.current.scrollLeft += left + width / 2 - (box.left + box.width / 2)
  }, [selected.position])
  return (
    <Box
      component="nav"
      ref={strip}
      aria-label={t('roadmap.levels')}
      sx={{ overflowX: 'auto', scrollbarWidth: 'thin' }}
    >
      <Box
        component="ul"
        sx={{
          listStyle: 'none',
          m: 0,
          p: 0.5,
          display: 'grid',
          gridAutoFlow: 'column',
          gridAutoColumns: 'minmax(104px, 1fr)',
        }}
      >
        {levels.map((level) => {
          const { solved, total } = countSolved(problemsOf([level]))
          const active = level.position === selected.position
          return (
            <Box component="li" key={level.position} sx={{ display: 'flex' }}>
              <Box
                component={Link}
                to={`?level=${level.position}`}
                replace
                preventScrollReset
                aria-current={active ? 'true' : undefined}
                sx={{
                  width: '100%',
                  display: 'flex',
                  flexDirection: 'column',
                  alignItems: 'center',
                  color: 'text.primary',
                  textAlign: 'center',
                  textDecoration: 'none',
                  borderRadius: 2,
                  '&:hover .level-balloon': { rotate: '4deg' },
                }}
              >
                <Stack
                  sx={{
                    height: RISE + (BALLOON * 82) / 64 + TETHER,
                    justifyContent: 'flex-end',
                    alignItems: 'center',
                  }}
                >
                  <Box
                    className="level-balloon"
                    sx={{ transition: 'rotate .25s ease-out', transformOrigin: '50% 130%' }}
                  >
                    <Balloon
                      position={level.position + 1}
                      level={solved / total}
                      size={BALLOON}
                      label={String(level.position)}
                    />
                  </Box>
                  <Box
                    sx={{
                      width: '1.5px',
                      height: TETHER + Math.round((RISE * solved) / total),
                      bgcolor: 'text.secondary',
                      opacity: 0.55,
                      transition: 'height 1s cubic-bezier(.2,.8,.2,1)',
                      '@starting-style': { height: TETHER },
                    }}
                  />
                </Stack>
                <Box
                  sx={{
                    width: '100%',
                    flex: 1,
                    borderTop: '5px solid',
                    borderColor: `accent.${levelAccent(level.position)}.${active ? 'solid' : 'soft'}`,
                    bgcolor: active ? `accent.${levelAccent(level.position)}.soft` : undefined,
                    borderRadius: '0 0 12px 12px',
                    px: 0.75,
                    pt: 1,
                    pb: 0.5,
                  }}
                >
                  <Typography variant="body2" sx={{ fontWeight: active ? 700 : 500 }}>
                    {pick(level.title, level.title_vi)}
                  </Typography>
                  <Typography variant="caption" className="tabular">
                    {t('roadmap.count', { solved, total })}
                  </Typography>
                </Box>
              </Box>
            </Box>
          )
        })}
      </Box>
    </Box>
  )
}

export function RoadmapPage() {
  const { t } = useTranslation()
  const { pick } = useLocalized()
  const [params] = useSearchParams()
  const query = useQuery(roadmapQuery)
  useTitle(t('nav.roadmap'))

  const levels = query.data?.levels ?? []
  const contestId = query.data?.contest_id ?? 0
  const all = problemsOf(levels)
  const { solved, total } = countSolved(all)
  const next = all.find((problem) => !problem.is_complete)
  const wanted = params.get('level')
  const selected =
    levels.find((level) => String(level.position) === wanted) ?? currentLevel(levels) ?? levels[0]

  return (
    <>
      <PageHeader accent="purple" title={t('nav.roadmap')} description={t('roadmap.lead')} />
      {query.isPending && (
        <Stack spacing={4}>
          <Skeleton variant="rounded" height={260} sx={{ borderRadius: '20px' }} />
          <ListSkeleton rows={4} height={84} />
        </Stack>
      )}
      {query.isError && <ErrorState error={query.error} onRetry={() => void query.refetch()} />}
      {query.data && !selected && (
        <EmptyState title={t('roadmap.empty')}>{t('roadmap.emptyBody')}</EmptyState>
      )}
      {selected && (
        <>
          <Box
            component="section"
            aria-label={t('roadmap.progress')}
            sx={{
              bgcolor: 'background.paper',
              border: '1px solid',
              borderColor: 'divider',
              borderRadius: '20px',
              p: { xs: 2, sm: 3 },
            }}
          >
            <Stack
              direction={{ xs: 'column', sm: 'row' }}
              sx={{ justifyContent: 'space-between', alignItems: { sm: 'center' }, gap: 2, mb: 1 }}
            >
              <Typography variant="h2" component="p">
                {t('roadmap.solvedOf', { solved, total })}
              </Typography>
              {next ? (
                <Button
                  component={Link}
                  to={`/contests/${contestId}/problems/${next.id}`}
                  state={FROM_ROADMAP}
                  variant="contained"
                >
                  {t(solved > 0 ? 'roadmap.continue' : 'roadmap.start', {
                    title: pick(next.title, next.title_vi),
                  })}
                </Button>
              ) : (
                <Typography>{t('roadmap.finished')}</Typography>
              )}
            </Stack>
            <LevelPicker levels={levels} selected={selected} />
          </Box>
          <Box sx={{ mt: 4, mb: 3 }}>
            <Cover accent={levelAccent(selected.position)} balloons={false}>
              <Typography variant="h2">
                {t('roadmap.levelTitle', {
                  number: selected.position,
                  title: pick(selected.title, selected.title_vi),
                })}
              </Typography>
              <Typography sx={{ mt: 0.5, maxWidth: '65ch' }}>
                {pick(selected.description, selected.description_vi)}
              </Typography>
            </Cover>
          </Box>
          <Stack spacing={3.5}>
            {selected.groups.map((group) => (
              <Box component="section" key={group.title}>
                <Typography
                  variant="h3"
                  sx={{ mb: 1.25, color: `accent.${levelAccent(selected.position)}.main` }}
                >
                  {pick(group.title, group.title_vi)}
                </Typography>
                <TopicList
                  heading="h4"
                  contestId={contestId}
                  topics={group.topics.map((topic) => ({
                    topic,
                    levelPosition: selected.position,
                  }))}
                />
              </Box>
            ))}
          </Stack>
        </>
      )}
    </>
  )
}
