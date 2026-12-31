import { Box, Stack, Typography } from '@mui/material'
import { useTranslation } from 'react-i18next'

import { isJudging } from '../api/queries'
import type { SubmissionDetail } from '../api/types'
import { formatMemory, formatTime } from '../lib/format'
import { StatusBadge } from './badges'
import { CodeBlock } from './CodeBlock'
import { OutputDiff } from './OutputDiff'
import { JudgingStrip, TestStrip } from './TestStrip'

/** Verdict, score, tests, and why it failed. Updates itself while the judge works. */
export function SubmissionResult({ submission }: { submission: SubmissionDetail }) {
  const { t } = useTranslation()
  const waiting = isJudging(submission.status)
  const failedSamples = submission.results.filter(
    (result) => result.sample && result.verdict !== 'AC',
  )
  return (
    <Stack spacing={2}>
      <Stack
        direction="row"
        sx={{ alignItems: 'center', columnGap: 3, rowGap: 0.5, flexWrap: 'wrap' }}
      >
        <Box role="status">
          <StatusBadge status={submission.status} large />
        </Box>
        {!waiting && submission.status !== 'SE' && (
          <Typography>
            {t('submission.scoreOf', { score: submission.score, max: submission.max_points })}
          </Typography>
        )}
        {!waiting && submission.tests_total > 0 && (
          <Typography variant="body2" color="text.secondary">
            {t('submission.summary', {
              passed: submission.tests_passed,
              total: submission.tests_total,
              time: formatTime(submission.time_ms),
              memory: formatMemory(submission.memory_kb),
            })}
          </Typography>
        )}
      </Stack>
      {waiting && <JudgingStrip />}
      {submission.results.length > 0 && <TestStrip tests={submission.results} />}
      {submission.status === 'SE' && <Typography>{t('submission.systemError')}</Typography>}
      {submission.compile_output && !waiting && (
        <CodeBlock title={t('submission.compilerOutput')} text={submission.compile_output} />
      )}
      {failedSamples.map(({ order_index, verdict, sample }) => (
        <Box component="section" key={order_index}>
          <Typography variant="h3" sx={{ mb: 1 }}>
            {t('submission.failedSample', { number: order_index, verdict: t(`status.${verdict}`) })}
          </Typography>
          <Stack spacing={1.5}>
            {sample?.input != null && (
              <CodeBlock
                title={t('problem.input')}
                text={sample.input}
                maxHeight={160}
                copyLabel={t('problem.copyInput')}
              />
            )}
            {sample?.expected != null && sample.output != null && (
              <OutputDiff expected={sample.expected} output={sample.output} />
            )}
          </Stack>
        </Box>
      ))}
    </Stack>
  )
}
