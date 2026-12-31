import { Box } from '@mui/material'

import type { SubmissionStatus } from '../api/types'

interface TestsPassedProps {
  item: { status: SubmissionStatus; tests_passed: number; tests_total: number }
}

/** "7/10" over a small bar. A dash when no test ran, like after a compilation error. */
export function TestsPassed({ item }: TestsPassedProps) {
  const { status, tests_passed: passed, tests_total: total } = item
  if (total === 0) return <span>–</span>
  return (
    <Box component="span" sx={{ display: 'inline-block', width: 58 }}>
      <Box component="span" className="tabular" sx={{ fontWeight: 600 }}>
        {passed}/{total}
      </Box>
      <Box
        component="span"
        aria-hidden="true"
        sx={{
          display: 'block',
          mt: 0.5,
          height: 5,
          borderRadius: 99,
          overflow: 'hidden',
          bgcolor: 'divider',
        }}
      >
        <Box
          component="span"
          sx={{
            display: 'block',
            height: '100%',
            width: `${(passed / total) * 100}%`,
            bgcolor: status === 'AC' ? 'success.main' : 'warning.main',
          }}
        />
      </Box>
    </Box>
  )
}
