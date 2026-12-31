import LightbulbOutlined from '@mui/icons-material/LightbulbOutlined'
import { Box, Button, Stack, Typography } from '@mui/material'
import { useState } from 'react'
import { useTranslation } from 'react-i18next'

import type { ProblemDetail } from '../../api/types'
import { Balloon } from '../../components/Balloon'
import { LevelBadge } from '../../components/badges'
import { CodeBlock } from '../../components/CodeBlock'
import { Markdown } from '../../components/Markdown'
import { splitHint } from '../../lib/hints'
import { useLocalized } from '../../lib/localized'

/** Closed until the reader asks: the hint gives the idea of the solution away. */
function Hint({ text }: { text: string }) {
  const { t } = useTranslation()
  const [open, setOpen] = useState(false)
  return (
    <Box sx={{ mt: 3 }}>
      <Button
        color="inherit"
        startIcon={<LightbulbOutlined />}
        aria-expanded={open}
        onClick={() => setOpen(!open)}
        sx={{ color: 'accent.yellow.main', bgcolor: 'accent.yellow.soft', px: 2 }}
      >
        {t(open ? 'problem.hideHint' : 'problem.showHint')}
      </Button>
      {open && (
        <Box sx={{ mt: 1.25, px: 2, py: 1.5, borderRadius: 2, bgcolor: 'accent.yellow.soft' }}>
          <Markdown>{text}</Markdown>
        </Box>
      )}
    </Box>
  )
}

export function Statement({ problem }: { problem: ProblemDetail }) {
  const { t } = useTranslation()
  const { pick } = useLocalized()
  const { body, hint } = splitHint(pick(problem.statement_md, problem.statement_vi_md))
  const facts = [
    [t('problem.timeLimit'), `${problem.time_limit_ms / 1000} s`],
    [t('problem.memoryLimit'), `${problem.memory_limit_mb} MB`],
    [t('problems.points'), `${problem.points_earned} / ${problem.max_points}`],
  ]
  return (
    <Box component="article" sx={{ p: { xs: 2, md: 3 } }}>
      <Stack direction="row" sx={{ gap: 2, alignItems: 'flex-start' }}>
        <Balloon
          position={problem.position}
          level={problem.points_earned / problem.max_points}
          size={48}
        />
        <Box sx={{ minWidth: 0 }}>
          <Typography variant="h1" sx={{ fontSize: '1.5rem' }}>
            {pick(problem.title, problem.title_vi)}
          </Typography>
          <Stack
            direction="row"
            sx={{ mt: 1, gap: 2, flexWrap: 'wrap', typography: 'body2', color: 'text.secondary' }}
          >
            <LevelBadge level={problem.level} />
            {facts.map(([name, value]) => (
              <span key={name}>
                {name}:{' '}
                <Box component="strong" sx={{ color: 'text.primary' }}>
                  {value}
                </Box>
              </span>
            ))}
          </Stack>
        </Box>
      </Stack>
      <Box sx={{ mt: 3 }}>
        <Markdown>{body}</Markdown>
      </Box>
      {problem.checker_type === 'float' && (
        <Typography variant="body2" sx={{ mt: 2 }}>
          {t('problem.floatNote', { epsilon: problem.float_epsilon })}
        </Typography>
      )}
      {problem.samples.map((sample, index) => (
        <Box component="section" key={index} sx={{ mt: 3 }}>
          <Typography variant="h3" component="h2" sx={{ mb: 1 }}>
            {t('problem.sample', { number: index + 1 })}
          </Typography>
          <Box
            sx={{ display: 'grid', gridTemplateColumns: { xs: '1fr', sm: '1fr 1fr' }, gap: 1.5 }}
          >
            <CodeBlock
              title={t('problem.input')}
              text={sample.input}
              copyLabel={t('problem.copyInput')}
            />
            <CodeBlock
              title={t('problem.output')}
              text={sample.output}
              copyLabel={t('problem.copyOutput')}
            />
          </Box>
        </Box>
      ))}
      {hint && <Hint key={problem.id} text={hint} />}
    </Box>
  )
}
