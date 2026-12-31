import { Box, Tooltip } from '@mui/material'
import { useTranslation } from 'react-i18next'

import type { TestVerdict } from '../api/types'
import { formatMemory, formatTime } from '../lib/format'

interface Test {
  order_index: number
  verdict: TestVerdict
  time_ms: number
  memory_kb: number
}

const cell = {
  flex: '1 1 30px',
  minWidth: 26,
  maxWidth: 60,
  height: 34,
  borderRadius: '7px',
  display: 'grid',
  placeItems: 'center',
} as const

/** One cell per test. They appear one after another, in the order the judge ran them. */
export function TestStrip({ tests }: { tests: Test[] }) {
  const { t } = useTranslation()
  const stagger = Math.min(70, 900 / Math.max(1, tests.length))
  return (
    <Box
      component="ol"
      aria-label={t('tests.label')}
      sx={{ listStyle: 'none', m: 0, p: 0, display: 'flex', flexWrap: 'wrap', gap: '4px' }}
    >
      {tests.map((test, index) => {
        const passed = test.verdict === 'AC'
        const text = t('tests.cell', {
          number: test.order_index,
          verdict: t(`status.${test.verdict}`),
        })
        return (
          <Tooltip
            key={test.order_index}
            title={`${text}, ${formatTime(test.time_ms)}, ${formatMemory(test.memory_kb)}`}
          >
            <Box
              component="li"
              sx={{
                ...cell,
                bgcolor: passed ? 'success.main' : 'transparent',
                color: passed ? 'background.paper' : 'error.main',
                border: '2px solid',
                borderColor: passed ? 'success.main' : 'error.main',
                fontSize: '0.75rem',
                fontWeight: 700,
                animation: 'test-pop .26s cubic-bezier(.3,1.500,.6,1) both',
                animationDelay: `${index * stagger}ms`,
              }}
            >
              <span aria-hidden="true">{passed ? test.order_index : test.verdict}</span>
              <span className="visually-hidden">{text}</span>
            </Box>
          </Tooltip>
        )
      })}
    </Box>
  )
}

export function JudgingStrip() {
  return (
    <Box
      aria-hidden="true"
      sx={{
        height: 34,
        borderRadius: '7px',
        background: (theme) =>
          `linear-gradient(100deg, ${theme.vars.palette.sky.main} 40%, ${theme.vars.palette.sky.deep} 50%, ${theme.vars.palette.sky.main} 60%) 0 0 / 200% 100%`,
        animation: 'judging-sweep 1.400s linear infinite',
      }}
    />
  )
}
