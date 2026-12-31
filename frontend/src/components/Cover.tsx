import { Box } from '@mui/material'
import type { ReactNode } from 'react'

import { ACCENTS, type AccentName } from '../theme/palette'
import { SQUARED_PAPER } from '../theme/paper'
import { Balloon } from './Balloon'

interface CoverProps {
  accent: AccentName
  children: ReactNode
  /** Balloons flying out of the corner. */
  balloons?: boolean
}

/** The coloured top of a page, like the cover of an exercise book: every subject has its own. */
export function Cover({ accent, children, balloons = true }: CoverProps) {
  const own = ACCENTS.indexOf(accent)
  return (
    <Box
      sx={{
        position: 'relative',
        overflow: 'hidden',
        borderRadius: '20px',
        px: { xs: 2.5, sm: 4 },
        py: { xs: 2.5, sm: 3.5 },
        bgcolor: `accent.${accent}.solid`,
        backgroundImage: SQUARED_PAPER,
        color: '#fff',
        '& .MuiButton-contained': {
          bgcolor: '#fff',
          color: '#17214a',
          '&:hover': { bgcolor: '#e9edff' },
        },
        '& .MuiButton-outlined': { color: '#fff', borderColor: 'rgb(255 255 255 / .7)' },
        '& :focus-visible': { outlineColor: '#fff' },
      }}
    >
      {balloons && (
        <Box
          aria-hidden="true"
          sx={{
            position: 'absolute',
            right: 28,
            top: 14,
            display: { xs: 'none', md: 'flex' },
            gap: 1,
          }}
        >
          {[2, 4, 7].map((step, index) => (
            <Box
              key={step}
              sx={{ mt: `${[34, 0, 22][index]}px`, rotate: `${[-9, 3, 10][index]}deg` }}
            >
              <Balloon
                position={((own + step) % ACCENTS.length) + 1}
                size={46}
                label={['a', '{}', '7'][index]}
              />
            </Box>
          ))}
        </Box>
      )}
      <Box sx={{ position: 'relative' }}>{children}</Box>
    </Box>
  )
}
