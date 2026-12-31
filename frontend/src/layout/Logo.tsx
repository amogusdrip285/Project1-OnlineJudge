import { Box, Typography } from '@mui/material'
import { Link } from 'react-router-dom'

export function Logo() {
  return (
    <Box
      component={Link}
      to="/"
      sx={{
        display: 'flex',
        alignItems: 'center',
        gap: 1,
        color: 'text.primary',
        textDecoration: 'none',
        borderRadius: 1,
      }}
    >
      <img src="/favicon.svg" alt="" width={32} height={32} />
      <Typography
        component="span"
        variant="h3"
        sx={{ fontSize: '1.1875rem', whiteSpace: 'nowrap' }}
      >
        Online Judge
      </Typography>
    </Box>
  )
}
