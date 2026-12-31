import { Alert, Box, Button, Stack, TextField, Typography } from '@mui/material'
import { useTranslation } from 'react-i18next'

import type { ProblemDetail, RunDetail } from '../../api/types'
import { CodeBlock } from '../../components/CodeBlock'
import { OutputDiff } from '../../components/OutputDiff'
import { JudgingStrip } from '../../components/TestStrip'
import { normalizeOutput } from '../../lib/diff'
import { formatMemory, formatTime } from '../../lib/format'
import { MONO_FONT } from '../../theme/theme'

interface RunPanelProps {
  problem: ProblemDetail
  input: string
  onInput: (value: string) => void
  run: RunDetail | undefined
  /** The input `run` was started with; the box may have changed since. */
  ranInput: string | null
  busy: boolean
}

export function RunPanel({ problem, input, onInput, run, ranInput, busy }: RunPanelProps) {
  const { t } = useTranslation()
  const sample = problem.samples.find((item) => item.input === ranInput)
  const comparable = run?.verdict === 'OK' && sample && problem.checker_type === 'exact'
  const matches = comparable && normalizeOutput(run.stdout ?? '') === normalizeOutput(sample.output)

  return (
    <Box sx={{ display: 'grid', gridTemplateColumns: { xs: '1fr', lg: '1fr 1fr' }, gap: 2 }}>
      <Box>
        <Stack
          direction="row"
          sx={{ alignItems: 'center', gap: 0.5, flexWrap: 'wrap', mb: 0.75, minHeight: 32 }}
        >
          <Typography
            variant="body2"
            component="label"
            htmlFor="run-input"
            sx={{ fontWeight: 600, mr: 1 }}
          >
            {t('run.input')}
          </Typography>
          {problem.samples.map((item, index) => (
            <Button key={index} size="small" onClick={() => onInput(item.input)}>
              {t('problem.sample', { number: index + 1 })}
            </Button>
          ))}
        </Stack>
        <TextField
          id="run-input"
          multiline
          fullWidth
          minRows={4}
          maxRows={10}
          value={input}
          onChange={(event) => onInput(event.target.value)}
          slotProps={{
            htmlInput: { spellCheck: false, sx: { fontFamily: MONO_FONT, fontSize: '0.8125rem' } },
          }}
        />
      </Box>
      <Box role="status" sx={{ minWidth: 0 }}>
        {busy ? (
          <Stack spacing={1}>
            <Typography variant="body2" sx={{ fontWeight: 600, lineHeight: '32px' }}>
              {t('run.running')}
            </Typography>
            <JudgingStrip />
          </Stack>
        ) : !run ? (
          <Typography variant="body2" color="text.secondary" sx={{ pt: 0.75, maxWidth: '48ch' }}>
            {t('run.hint')}
          </Typography>
        ) : (
          <Stack spacing={1.5}>
            {run.status === 'SE' && <Alert severity="warning">{t('run.systemError')}</Alert>}
            {run.status === 'CE' && (
              <CodeBlock title={t('status.CE')} text={run.compile_output ?? ''} maxHeight={260} />
            )}
            {run.verdict && run.verdict !== 'OK' && (
              <Alert severity="error">{t(`status.${run.verdict}`)}</Alert>
            )}
            {comparable && (
              <Alert severity={matches ? 'success' : 'warning'}>
                {t(matches ? 'run.matchesSample' : 'run.differsFromSample')}
              </Alert>
            )}
            {run.status === 'DONE' &&
              (comparable && !matches ? (
                <OutputDiff expected={sample.output} output={run.stdout ?? ''} />
              ) : (
                <CodeBlock
                  title={t('run.output', {
                    time: formatTime(run.time_ms),
                    memory: formatMemory(run.memory_kb),
                  })}
                  text={run.stdout ?? ''}
                  copyLabel={t('problem.copyOutput')}
                  maxHeight={260}
                />
              ))}
            {run.stderr && <CodeBlock title={t('run.stderr')} text={run.stderr} maxHeight={200} />}
          </Stack>
        )}
      </Box>
    </Box>
  )
}
