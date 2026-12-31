import { Box, Typography } from '@mui/material'

import type { AccentName } from '../theme/palette'

export interface Figure {
  accent: AccentName
  value: string
  label: string
}

/** A row of important numbers, each in its own colour. */
export function Figures({ items, small }: { items: Figure[]; small?: boolean }) {
  return (
    <Box
      component="dl"
      sx={{
        m: 0,
        display: 'grid',
        gap: 1.5,
        gridTemplateColumns: {
          xs: '1fr 1fr',
          sm: `repeat(auto-fit, minmax(${small ? 104 : 140}px, 1fr))`,
        },
      }}
    >
      {items.map(({ accent, value, label }) => (
        <Box
          key={label}
          sx={{
            display: 'flex',
            flexDirection: 'column-reverse',
            justifyContent: 'flex-end',
            borderRadius: 2,
            px: small ? 1.75 : 2.5,
            py: small ? 1.25 : 2,
            bgcolor: `accent.${accent}.soft`,
          }}
        >
          <Typography component="dt" variant={small ? 'caption' : 'body2'}>
            {label}
          </Typography>
          <Typography
            component="dd"
            variant="h1"
            className="tabular"
            sx={{
              m: 0,
              fontSize: small ? '1.5rem' : '2.125rem',
              color: `accent.${accent}.main`,
            }}
          >
            {value}
          </Typography>
        </Box>
      ))}
    </Box>
  )
}
