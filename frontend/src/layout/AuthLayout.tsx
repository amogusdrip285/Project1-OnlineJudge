import { Box, Stack, Typography } from '@mui/material'
import type { FormEvent, ReactNode } from 'react'

import { Balloon } from '../components/Balloon'
import { SQUARED_PAPER } from '../theme/paper'
import { Logo } from './Logo'
import { LanguageToggle, ThemeToggle } from './Preferences'

const STRINGS = [150, 230, 110, 290, 180]

interface Props {
  title: string
  hint: string
  onSubmit: (event: FormEvent) => void
  children: ReactNode
  /** Below the form: the way to the other page. */
  footer: ReactNode
}

/** The frame of the sign-in and sign-up pages. */
export function AuthLayout({ title, hint, onSubmit, children, footer }: Props) {
  return (
    <Box
      sx={{
        minHeight: '100vh',
        bgcolor: 'sky.main',
        backgroundImage: SQUARED_PAPER,
        display: 'flex',
        flexDirection: 'column',
        overflow: 'hidden',
        position: 'relative',
      }}
    >
      <Box
        component="header"
        sx={{ display: 'flex', alignItems: 'center', px: { xs: 2, md: 4 }, height: 76 }}
      >
        <Logo />
        <Box sx={{ flex: 1 }} />
        <LanguageToggle />
        <ThemeToggle />
      </Box>
      <Box
        aria-hidden="true"
        sx={{
          position: 'absolute',
          bottom: 0,
          right: '7%',
          display: { xs: 'none', md: 'flex' },
          alignItems: 'flex-end',
          gap: 2.5,
        }}
      >
        {STRINGS.map((height, index) => (
          <Box key={height} sx={{ display: 'flex', flexDirection: 'column', alignItems: 'center' }}>
            <Balloon position={index + 1} size={84} />
            <Box sx={{ width: 2, height, bgcolor: 'text.primary', opacity: 0.35 }} />
          </Box>
        ))}
      </Box>
      <Box
        component="main"
        sx={{
          flex: 1,
          display: 'flex',
          alignItems: 'center',
          justifyContent: { xs: 'center', md: 'flex-start' },
          px: { xs: 2, md: '9%' },
          pt: 2,
          pb: { xs: 5, md: 8 },
        }}
      >
        <Box
          component="form"
          onSubmit={onSubmit}
          sx={{
            bgcolor: 'background.paper',
            borderRadius: '24px',
            p: { xs: 3, sm: 5 },
            width: '100%',
            maxWidth: 440,
            zIndex: 1,
          }}
        >
          <Typography variant="h1">{title}</Typography>
          <Typography color="text.secondary" sx={{ mt: 1, mb: 3 }}>
            {hint}
          </Typography>
          <Stack spacing={2.5}>{children}</Stack>
          <Typography sx={{ mt: 3 }}>{footer}</Typography>
        </Box>
      </Box>
    </Box>
  )
}
