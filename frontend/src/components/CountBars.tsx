import { Box, Typography } from '@mui/material'
import type { ReactNode } from 'react'

/** Horizontal bars for counts, the value at the end of each bar. */
interface CountRow {
  key: string
  label: ReactNode
  count: number
  color?: string
}

export function CountBars({ rows }: { rows: CountRow[] }) {
  const max = Math.max(1, ...rows.map((row) => row.count))
  return (
    <Box
      component="dl"
      sx={{
        m: 0,
        display: 'grid',
        gridTemplateColumns: 'max-content minmax(0, 1fr)',
        columnGap: 2,
        rowGap: 1.25,
        alignItems: 'center',
      }}
    >
      {rows.map((row) => (
        <Box key={row.key} sx={{ display: 'contents' }}>
          <Typography component="dt" variant="body2">
            {row.label}
          </Typography>
          <Box component="dd" sx={{ m: 0, display: 'flex', alignItems: 'center', gap: 1 }}>
            <Box
              sx={{
                // Leaves room for the number next to the longest bar.
                width: `calc((100% - 48px) * ${row.count / max})`,
                minWidth: 3,
                height: 16,
                bgcolor: row.color ?? 'primary.main',
                borderRadius: '0 4px 4px 0',
              }}
            />
            <Typography component="span" variant="body2" className="tabular">
              {row.count}
            </Typography>
          </Box>
        </Box>
      ))}
    </Box>
  )
}
