import ExpandMoreRounded from '@mui/icons-material/ExpandMoreRounded'
import { Box, Button, ButtonBase, Stack, Typography, type TypographyProps } from '@mui/material'
import { useId, useRef, useState } from 'react'
import { useTranslation } from 'react-i18next'
import { Link } from 'react-router-dom'

import type { RoadmapProblem, RoadmapTopic } from '../api/types'
import { useLocalized } from '../lib/localized'
import { countSolved, FROM_ROADMAP, previewOf } from '../lib/roadmap'
import { LevelBadge, SolvedMark } from './badges'
import { Balloon } from './Balloon'
import { Sheet } from './lists'

interface TopicListProps {
  topics: { topic: RoadmapTopic; levelPosition: number }[]
  contestId: number
  heading: TypographyProps<'h3'>['component']
}

function ProblemRow({ problem, contestId }: { problem: RoadmapProblem; contestId: number }) {
  const { pick } = useLocalized()
  return (
    <Box
      component="li"
      sx={{
        position: 'relative',
        display: 'grid',
        gridTemplateColumns: { xs: '1fr 24px', sm: 'minmax(0, 1fr) 130px 24px' },
        alignItems: 'center',
        columnGap: 2,
        px: 1.25,
        py: 0.875,
        ml: { xs: -1.25, md: 0 },
        borderRadius: 1,
        transition: 'background-color .15s',
        '&:hover': { bgcolor: 'action.hover' },
      }}
    >
      <Typography
        component={Link}
        to={`/contests/${contestId}/problems/${problem.id}`}
        state={FROM_ROADMAP}
        sx={{
          fontWeight: 600,
          color: 'text.primary',
          textDecoration: 'none',
          '&::after': { content: '""', position: 'absolute', inset: 0 },
        }}
      >
        {pick(problem.title, problem.title_vi)}
      </Typography>
      <Box sx={{ typography: 'body2', gridRow: { xs: 2, sm: 'auto' } }}>
        <LevelBadge level={problem.level} />
      </Box>
      <Box sx={{ gridColumn: { xs: 2, sm: 'auto' }, gridRow: { xs: 1, sm: 'auto' } }}>
        {problem.is_complete && <SolvedMark />}
      </Box>
    </Box>
  )
}

/** Opened topics stay open while the student visits a problem and comes back. */
const OPEN_KEY = 'oj.roadmap.open'
const readOpen = (): string[] => {
  try {
    return (sessionStorage.getItem(OPEN_KEY) ?? '').split(' ').filter(Boolean)
  } catch {
    return []
  }
}

function useOpenTopic(slug: string) {
  const [open, setOpen] = useState(() => readOpen().includes(slug))
  const toggle = () => {
    const others = readOpen().filter((other) => other !== slug)
    try {
      sessionStorage.setItem(OPEN_KEY, (open ? others : [...others, slug]).join(' '))
    } catch {
      // Without storage the topic only stays open on this page.
    }
    setOpen(!open)
  }
  return [open, toggle] as const
}

interface TopicProps {
  topic: RoadmapTopic
  levelPosition: number
  contestId: number
  heading: TopicListProps['heading']
}

function Topic({ topic, levelPosition, contestId, heading }: TopicProps) {
  const { t } = useTranslation()
  const { pick } = useLocalized()
  const [open, toggle] = useOpenTopic(topic.slug)
  const listId = useId()
  const row = useRef<HTMLElement>(null)
  const { solved, total } = countSolved(topic.problems)
  const preview = previewOf(topic.problems)
  const hidden = total - preview.length
  const title = pick(topic.title, topic.title_vi)

  const closeOrOpen = () => {
    toggle()
    // Closing a long list from its end: don't leave the reader somewhere further down the page.
    if (open) requestAnimationFrame(() => row.current?.scrollIntoView({ block: 'nearest' }))
  }

  return (
    <Box
      component="li"
      ref={row}
      sx={{
        display: 'grid',
        gridTemplateColumns: { xs: '1fr', md: 'minmax(0, 5fr) minmax(0, 6fr)' },
        columnGap: 4,
        rowGap: 1,
        px: { xs: 2, sm: 3 },
        py: 2,
        scrollMarginTop: '80px',
        '& + &': { borderTop: '1px solid', borderColor: 'divider' },
      }}
    >
      <Stack
        direction="row"
        sx={{
          position: 'relative',
          gap: 2,
          alignSelf: 'start',
          borderRadius: 1,
          ...(hidden > 0 && { '&:hover .topic-title': { textDecoration: 'underline' } }),
        }}
      >
        <Balloon position={levelPosition + 1} level={solved / total} size={30} label="" />
        <Box sx={{ minWidth: 0 }}>
          <Typography variant="h4" component={heading ?? 'h3'}>
            {hidden > 0 ? (
              <ButtonBase
                className="topic-title"
                onClick={closeOrOpen}
                aria-expanded={open}
                aria-controls={listId}
                disableRipple
                sx={{
                  font: 'inherit',
                  textAlign: 'left',
                  // The whole description is the button, not only the title.
                  '&::after': { content: '""', position: 'absolute', inset: 0, borderRadius: 1 },
                  '&.Mui-focusVisible::after': { outline: '2px solid', outlineOffset: 4 },
                }}
              >
                {title}
              </ButtonBase>
            ) : (
              title
            )}
          </Typography>
          <Typography variant="body2" color="text.secondary" sx={{ mt: 0.25 }}>
            {pick(topic.description, topic.description_vi)}
          </Typography>
          <Typography variant="body2" className="tabular" sx={{ mt: 0.5, fontWeight: 600 }}>
            {t('roadmap.solvedCount', { solved, total })}
          </Typography>
        </Box>
      </Stack>
      <Box sx={{ minWidth: 0, pl: { xs: 5.75, md: 0 } }}>
        <Box
          component="ul"
          id={listId}
          aria-label={t('roadmap.problemsOf', { topic: title })}
          sx={{ listStyle: 'none', m: 0, p: 0 }}
        >
          {(open ? topic.problems : preview).map((problem) => (
            <ProblemRow key={problem.id} problem={problem} contestId={contestId} />
          ))}
        </Box>
        {hidden > 0 && (
          <Button
            size="small"
            onClick={closeOrOpen}
            aria-expanded={open}
            aria-controls={listId}
            aria-label={
              open
                ? t('roadmap.showLessOf', { topic: title })
                : t('roadmap.showMoreOf', { count: hidden, topic: title })
            }
            endIcon={
              <ExpandMoreRounded
                sx={{ transition: 'rotate .2s', rotate: open ? '180deg' : undefined }}
              />
            }
            sx={{ mt: 0.5, ml: { xs: -1.25, md: 0 }, px: 1.25 }}
          >
            {open ? t('roadmap.showLess') : t('roadmap.showMore', { count: hidden })}
          </Button>
        )}
      </Box>
    </Box>
  )
}

/** Topics of the roadmap, each with its next few problems; pressing a topic shows all of them.
 *  A topic's balloon has the colour of its level and fills as its problems are solved. */
export function TopicList({ topics, contestId, heading }: TopicListProps) {
  return (
    <Sheet flush>
      <Box component="ul" sx={{ listStyle: 'none', m: 0, p: 0 }}>
        {topics.map(({ topic, levelPosition }) => (
          <Topic
            key={topic.slug}
            topic={topic}
            levelPosition={levelPosition}
            contestId={contestId}
            heading={heading}
          />
        ))}
      </Box>
    </Sheet>
  )
}
