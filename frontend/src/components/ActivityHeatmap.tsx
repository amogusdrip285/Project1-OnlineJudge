import { Box, Tooltip, Typography } from '@mui/material'
import { useTranslation } from 'react-i18next'

import { heatmapDays, STEPS, todayInVietnam } from '../lib/heatmap'

const stepOf = (count: number, max: number) => (count === 0 ? 0 : Math.ceil((count / max) * STEPS))
const fill = (step: number) =>
  step === 0
    ? 'var(--mui-palette-divider)'
    : `color-mix(in srgb, var(--mui-palette-primary-main) ${[0, 35, 55, 78, 100][step]}%, var(--mui-palette-background-paper))`

const cell = { width: 15, height: 15, borderRadius: '4px' }

export function ActivityHeatmap({ activity }: { activity: { date: string; count: number }[] }) {
  const { t, i18n } = useTranslation()
  const days = heatmapDays(activity, todayInVietnam())
  const max = Math.max(1, ...days.map((day) => day.count))
  const total = days.reduce((sum, day) => sum + day.count, 0)
  const format = new Intl.DateTimeFormat(i18n.language === 'vi' ? 'vi-VN' : 'en-GB', {
    day: 'numeric',
    month: 'long',
    timeZone: 'UTC',
  })
  return (
    <Box>
      <Typography color="text.secondary" variant="body2" sx={{ mb: 2 }}>
        {t('profile.activityTotal', { count: total })}
      </Typography>
      <Box
        role="img"
        aria-label={t('profile.activityTotal', { count: total })}
        sx={{
          display: 'grid',
          gridTemplateRows: 'repeat(7, 15px)',
          gridAutoFlow: 'column',
          gridAutoColumns: 15,
          gap: '3px',
          overflowX: 'auto',
          pb: 1,
        }}
      >
        {days.map((day, index) => (
          <Tooltip
            key={day.date}
            describeChild
            title={t('profile.activityDay', {
              count: day.count,
              date: format.format(new Date(day.date)),
            })}
          >
            <Box
              sx={{
                ...cell,
                bgcolor: fill(stepOf(day.count, max)),
                gridRowStart: index === 0 ? day.weekday + 1 : undefined,
              }}
            />
          </Tooltip>
        ))}
      </Box>
      <Box
        aria-hidden="true"
        sx={{
          display: 'flex',
          alignItems: 'center',
          gap: '3px',
          mt: 1,
          typography: 'caption',
          color: 'text.secondary',
        }}
      >
        <Box component="span" sx={{ mr: 0.5 }}>
          {t('profile.less')}
        </Box>
        {[0, 1, 2, 3, 4].map((step) => (
          <Box key={step} sx={{ ...cell, bgcolor: fill(step) }} />
        ))}
        <Box component="span" sx={{ ml: 0.5 }}>
          {t('profile.more')}
        </Box>
      </Box>
    </Box>
  )
}
