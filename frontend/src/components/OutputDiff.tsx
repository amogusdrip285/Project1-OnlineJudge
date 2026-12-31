import { Box, Typography } from '@mui/material'
import { useMemo } from 'react'
import { useTranslation } from 'react-i18next'

import { diffRows, type DiffLine } from '../lib/diff'

function Side({ line, mark, color }: { line: DiffLine; mark: string; color: string }) {
  const highlighted = line.changed && line.text !== null
  return (
    <Box
      component="td"
      sx={{
        width: '50%',
        verticalAlign: 'top',
        px: 1,
        py: '1px',
        whiteSpace: 'pre-wrap',
        overflowWrap: 'anywhere',
        boxShadow: highlighted ? `inset 3px 0 0 var(--mui-palette-${color}-main)` : 'none',
        bgcolor: highlighted
          ? `color-mix(in srgb, var(--mui-palette-${color}-main) 14%, transparent)`
          : 'transparent',
      }}
    >
      <Box component="span" aria-hidden="true" sx={{ opacity: 0.6, userSelect: 'none' }}>
        {highlighted ? `${mark} ` : '  '}
      </Box>
      {line.text}
    </Box>
  )
}

export function OutputDiff({ expected, output }: { expected: string; output: string }) {
  const { t } = useTranslation()
  const rows = useMemo(() => diffRows(expected, output), [expected, output])
  return (
    <Box
      sx={{
        border: '1px solid',
        borderColor: 'divider',
        borderRadius: 1,
        overflow: 'auto',
        maxHeight: 360,
      }}
    >
      <Box
        component="table"
        sx={{
          width: '100%',
          minWidth: 420,
          tableLayout: 'fixed',
          borderCollapse: 'collapse',
          fontFamily: "'JetBrains Mono Variable', monospace",
          fontSize: '0.8125rem',
          '& td + td, & th + th': { borderLeft: '1px solid', borderColor: 'divider' },
        }}
      >
        <thead>
          <tr>
            {[t('submission.expected'), t('submission.yourOutput')].map((title) => (
              <Typography
                key={title}
                component="th"
                variant="body2"
                sx={{ p: 1, textAlign: 'left', fontWeight: 600 }}
              >
                {title}
              </Typography>
            ))}
          </tr>
        </thead>
        <tbody>
          {rows.map((row, index) => (
            <tr key={index}>
              <Side line={row.left} mark="−" color="success" />
              <Side line={row.right} mark="+" color="error" />
            </tr>
          ))}
        </tbody>
      </Box>
    </Box>
  )
}
