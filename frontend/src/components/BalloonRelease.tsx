import { Box, Portal } from '@mui/material'
import { useEffect } from 'react'

import { Balloon } from './Balloon'

const DURATION_MS = 2600

/** Shown once when a solution is accepted: the problem's balloon floats up and away. */
export function BalloonRelease({ position, onDone }: { position: number; onDone: () => void }) {
  useEffect(() => {
    const timer = setTimeout(onDone, DURATION_MS)
    return () => clearTimeout(timer)
  }, [onDone])
  return (
    <Portal>
      <Box
        aria-hidden="true"
        sx={{
          position: 'fixed',
          left: 'calc(50% - 60px)',
          bottom: 0,
          zIndex: 'tooltip',
          pointerEvents: 'none',
          animation: `balloon-ascend ${DURATION_MS}ms cubic-bezier(.45,.05,.65,.95) both`,
          '@media (prefers-reduced-motion: reduce)': { display: 'none' },
        }}
      >
        <Balloon position={position} size={120} />
        <Box sx={{ width: 2, height: 160, mx: 'auto', bgcolor: 'text.secondary', opacity: 0.5 }} />
      </Box>
    </Portal>
  )
}
