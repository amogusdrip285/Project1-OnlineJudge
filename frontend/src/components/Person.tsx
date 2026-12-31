import { Box, Typography } from '@mui/material'
import type { ReactNode } from 'react'

import { accentFor } from '../lib/accents'

/** Vietnamese names put the given name last: "Nguyen Van A" → A. */
const initialOf = (fullName: string, username: string) =>
  (fullName.trim().split(/\s+/).at(-1)?.[0] ?? username[0]).toUpperCase()

interface PersonProps {
  username: string
  fullName: string
  size?: number
}

export function PersonIcon({ username, fullName, size = 34 }: PersonProps) {
  return (
    <Box
      component="span"
      aria-hidden="true"
      data-initial={initialOf(fullName, username)}
      sx={{
        width: size,
        height: size,
        flexShrink: 0,
        borderRadius: '50%',
        display: 'grid',
        placeItems: 'center',
        bgcolor: `accent.${accentFor(username)}.solid`,
        color: '#fff',
        fontSize: `${size * 0.44}px`,
        fontWeight: 700,
        // Drawn with CSS so it isn't part of the name when read aloud or copied.
        '&::before': { content: 'attr(data-initial)' },
      }}
    />
  )
}

export function Person({ username, fullName, note }: PersonProps & { note?: ReactNode }) {
  return (
    <Box sx={{ display: 'flex', alignItems: 'center', gap: 1.25, minWidth: 0 }}>
      <PersonIcon username={username} fullName={fullName} size={30} />
      <Box sx={{ minWidth: 0 }}>
        <Typography variant="body2" noWrap sx={{ fontWeight: 600 }}>
          {fullName || username}
        </Typography>
        <Typography variant="caption" component="div" color="text.secondary" noWrap>
          {note ?? username}
        </Typography>
      </Box>
    </Box>
  )
}
