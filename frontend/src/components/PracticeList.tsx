import { Box, Stack, Typography } from '@mui/material'
import { useTranslation } from 'react-i18next'
import { Link } from 'react-router-dom'

import type { PracticeProblem } from '../api/types'
import { useLocalized } from '../lib/localized'
import { LevelBadge, SolvedMark, Tag } from './badges'
import { Sheet } from './lists'

export function PracticeList({ problems }: { problems: PracticeProblem[] }) {
  const { t } = useTranslation()
  const { pick, tagName } = useLocalized()
  return (
    <Sheet flush>
      <Box component="ul" sx={{ listStyle: 'none', m: 0, p: 0 }}>
        {problems.map((problem) => (
          <Box
            component="li"
            key={problem.id}
            sx={{
              position: 'relative',
              display: 'grid',
              gridTemplateColumns: { xs: '1fr auto', md: 'minmax(0, 1fr) 120px 190px 28px' },
              alignItems: 'center',
              gap: 2,
              px: { xs: 2, sm: 3 },
              py: 1.75,
              '& + &': { borderTop: '1px solid', borderColor: 'divider' },
              transition: 'background-color .15s',
              '&:hover': { bgcolor: 'action.hover' },
            }}
          >
            <Box sx={{ minWidth: 0 }}>
              <Typography
                component={Link}
                to={`/contests/${problem.contest_id}/problems/${problem.id}`}
                sx={{
                  fontWeight: 600,
                  color: 'text.primary',
                  textDecoration: 'none',
                  '&::after': { content: '""', position: 'absolute', inset: 0 },
                }}
              >
                {pick(problem.title, problem.title_vi)}
              </Typography>
              <Stack direction="row" sx={{ gap: 0.75, mt: 0.75, flexWrap: 'wrap' }}>
                {problem.tags.map((name) => (
                  <Tag key={name} name={name}>
                    {tagName(name)}
                  </Tag>
                ))}
              </Stack>
            </Box>
            <Box sx={{ typography: 'body2' }}>
              <LevelBadge level={problem.level} />
            </Box>
            <Typography
              variant="body2"
              color="text.secondary"
              component={Link}
              to={`/contests/${problem.contest_id}/problems/${problem.id}?tab=results`}
              sx={{
                display: { xs: 'none', md: 'block' },
                position: 'relative', // above the link that covers the row
                zIndex: 1,
                textDecoration: 'none',
                '&:hover': { color: 'primary.main', textDecoration: 'underline' },
              }}
            >
              {t('practice.solvedBy', { count: problem.solved_count })}
            </Typography>
            <Box sx={{ display: { xs: 'none', md: 'block' } }}>
              {problem.is_complete && <SolvedMark />}
            </Box>
          </Box>
        ))}
      </Box>
    </Sheet>
  )
}
