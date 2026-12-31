import PlayArrowRounded from '@mui/icons-material/PlayArrowRounded'
import { Box, Button, Stack, ToggleButton, ToggleButtonGroup, Typography } from '@mui/material'
import { useEffect, useState } from 'react'
import { useTranslation } from 'react-i18next'

import type { TestVerdict } from '../api/types'
import { MONO_FONT } from '../theme/theme'
import { Balloon } from './Balloon'

type NumberType = 'int' | 'long long'

/** What our judge really answered for these two programs on seed problem P_ADD_SUB_MUL_DIV:
 *  tests 6–10 have a product above 2^31. */
const VERDICTS: Record<NumberType, TestVerdict[]> = {
  int: ['AC', 'AC', 'AC', 'AC', 'AC', 'WA', 'WA', 'WA', 'WA', 'WA'],
  'long long': Array<TestVerdict>(10).fill('AC'),
}
const TESTS = 10
const STEP_MS = 170
const RISE = 250

export function JudgeDemo() {
  const { t } = useTranslation()
  const [type, setType] = useState<NumberType>('int')
  const [shown, setShown] = useState(0)
  const [running, setRunning] = useState(false)

  useEffect(() => {
    if (!running) return
    const timer = setInterval(() => setShown((count) => count + 1), STEP_MS)
    return () => clearInterval(timer)
  }, [running])
  if (running && shown >= TESTS) setRunning(false)

  const results = VERDICTS[type].slice(0, shown)
  const passed = results.filter((verdict) => verdict === 'AC').length
  const done = shown >= TESTS

  const judge = () => {
    setShown(0)
    setRunning(true)
  }
  const choose = (next: NumberType | null) => {
    if (!next) return
    setType(next)
    setShown(0)
    setRunning(false)
  }

  return (
    <Box sx={{ display: 'flex', alignItems: 'flex-end', gap: { xs: 1.5, sm: 3 }, minWidth: 0 }}>
      <Box
        sx={{
          flex: 1,
          minWidth: 0,
          bgcolor: 'background.paper',
          borderRadius: '20px 20px 0 0',
          p: { xs: 2, sm: 3 },
          pb: { xs: 2.5, sm: 3.5 },
        }}
      >
        <Typography variant="h3" component="h2">
          {t('demo.title')}
        </Typography>
        <Typography variant="body2" color="text.secondary" sx={{ mt: 0.5 }}>
          {t('demo.task')}
        </Typography>

        <Stack direction="row" sx={{ alignItems: 'center', gap: 1.5, mt: 2, flexWrap: 'wrap' }}>
          <Typography variant="body2" id="demo-type">
            {t('demo.storeAs')}
          </Typography>
          <ToggleButtonGroup
            exclusive
            size="small"
            value={type}
            onChange={(_, next: NumberType | null) => choose(next)}
            aria-labelledby="demo-type"
          >
            {(['int', 'long long'] as const).map((option) => (
              <ToggleButton
                key={option}
                value={option}
                sx={{ fontFamily: MONO_FONT, textTransform: 'none', px: 1.75, py: 0.5 }}
              >
                {option}
              </ToggleButton>
            ))}
          </ToggleButtonGroup>
        </Stack>

        <Box
          component="pre"
          sx={{
            m: 0,
            my: 2,
            fontSize: { xs: '0.75rem', sm: '0.875rem' },
            lineHeight: 1.7,
            overflowX: 'auto',
          }}
        >
          <Box
            component="mark"
            sx={{ bgcolor: 'sky.main', color: 'inherit', borderRadius: 0.5, px: 0.5, mx: -0.5 }}
          >
            {type}
          </Box>
          {
            ' a, b;\ncin >> a >> b;\ncout << a + b << "\\n" << a - b << "\\n"\n     << a * b << "\\n" << a / b << "\\n";'
          }
        </Box>

        <Box aria-hidden="true" sx={{ display: 'flex', gap: '4px' }}>
          {Array.from({ length: TESTS }, (_, index) => {
            const verdict = results[index]
            return (
              <Box
                key={index}
                sx={{
                  flex: 1,
                  height: 30,
                  borderRadius: '7px',
                  display: 'grid',
                  placeItems: 'center',
                  fontSize: '0.6875rem',
                  fontWeight: 700,
                  border: '2px solid',
                  transition: 'background-color .15s, border-color .15s',
                  borderColor: !verdict
                    ? 'divider'
                    : verdict === 'AC'
                      ? 'success.main'
                      : 'error.main',
                  bgcolor: verdict === 'AC' ? 'success.main' : 'transparent',
                  color: !verdict
                    ? 'text.secondary'
                    : verdict === 'AC'
                      ? 'background.paper'
                      : 'error.main',
                }}
              >
                {verdict === 'WA' ? 'WA' : index + 1}
              </Box>
            )
          })}
        </Box>

        <Stack direction="row" sx={{ alignItems: 'center', gap: 2, mt: 2, minHeight: 48 }}>
          <Button
            variant="contained"
            startIcon={<PlayArrowRounded />}
            onClick={judge}
            disabled={running}
            sx={{ flexShrink: 0 }}
          >
            {t('demo.judge')}
          </Button>
          <Typography
            variant="body2"
            role="status"
            sx={{ minHeight: '2.6em', display: 'flex', alignItems: 'center' }}
          >
            {done && t(type === 'int' ? 'demo.partial' : 'demo.accepted')}
          </Typography>
        </Stack>
      </Box>

      <Box
        aria-hidden="true"
        sx={{
          width: { xs: 60, sm: 104 },
          flexShrink: 0,
          display: 'flex',
          flexDirection: 'column',
          justifyContent: 'flex-end',
          alignItems: 'center',
          height: { xs: 360, sm: 430 },
          '& svg': { width: '100%', height: 'auto' },
        }}
      >
        <Balloon position={1} level={passed / TESTS} size={104} />
        <Box
          sx={{
            width: 2,
            bgcolor: 'text.primary',
            opacity: 0.45,
            height: 24 + (RISE * passed) / TESTS,
            transition: 'height .5s cubic-bezier(.2,.8,.2,1)',
          }}
        />
      </Box>
    </Box>
  )
}
