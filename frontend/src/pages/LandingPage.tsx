import { Box, Button, Container, Stack, Typography } from '@mui/material'
import { useTranslation } from 'react-i18next'
import { Link } from 'react-router-dom'

import { Balloon } from '../components/Balloon'
import { Cover } from '../components/Cover'
import { JudgeDemo } from '../components/JudgeDemo'
import { Logo } from '../layout/Logo'
import { LanguageToggle, ThemeToggle } from '../layout/Preferences'
import { SQUARED_PAPER } from '../theme/paper'
import { levelAccent } from '../lib/accents'
import { useTitle } from '../lib/hooks'

const LEVELS = [
  'first',
  'essential',
  'techniques',
  'foundations',
  'tools',
  'contest',
  'expert',
] as const
const STEPS = ['read', 'try', 'submit', 'fix'] as const

export function LandingPage() {
  const { t } = useTranslation()
  useTitle(undefined)
  return (
    <Box component="main" sx={{ minHeight: '100vh' }}>
      <Box
        sx={{
          bgcolor: 'sky.main',
          backgroundImage: SQUARED_PAPER,
          borderBottom: '6px solid',
          borderColor: 'sky.deep',
        }}
      >
        <Container maxWidth="lg">
          <Box
            component="header"
            sx={{ display: 'flex', alignItems: 'center', height: 76, gap: 0.5 }}
          >
            <Logo />
            <Box sx={{ flex: 1 }} />
            <Box sx={{ display: { xs: 'none', sm: 'block' } }}>
              <LanguageToggle />
            </Box>
            <ThemeToggle />
            <Button component={Link} to="/login" variant="contained" sx={{ ml: 1 }}>
              {t('login.action')}
            </Button>
          </Box>

          <Box
            sx={{
              display: 'grid',
              gridTemplateColumns: { xs: 'minmax(0, 1fr)', md: 'repeat(2, minmax(0, 1fr))' },
              columnGap: 4,
              rowGap: 3,
              pt: { xs: 4, md: 5 },
            }}
          >
            <Box sx={{ alignSelf: 'center', pb: { md: 8 } }}>
              <Typography
                variant="h1"
                sx={{
                  fontSize: 'clamp(2.125rem, 1.4rem + 2.6vw, 3.25rem)',
                  fontWeight: 850,
                  fontStretch: '128%',
                  lineHeight: 1.14,
                  textWrap: 'pretty',
                }}
              >
                {t('landing.title')}
              </Typography>
              <Typography sx={{ mt: 3, fontSize: '1.125rem', maxWidth: '44ch' }}>
                {t('landing.lead')}
              </Typography>
              <Stack direction="row" sx={{ mt: 4, gap: 2, alignItems: 'center', flexWrap: 'wrap' }}>
                <Button component={Link} to="/register" variant="contained" size="large">
                  {t('landing.register')}
                </Button>
                <Typography variant="body2" sx={{ maxWidth: '26ch' }}>
                  {t('landing.accounts')}
                </Typography>
              </Stack>
              <Box sx={{ display: { sm: 'none' }, mt: 2, ml: -1.5 }}>
                <LanguageToggle />
              </Box>
            </Box>
            <JudgeDemo />
          </Box>
        </Container>
      </Box>

      <Container maxWidth="lg" component="section" sx={{ py: { xs: 6, md: 9 } }}>
        <Typography variant="h2" sx={{ fontSize: '1.75rem' }}>
          {t('landing.learn.title')}
        </Typography>
        <Typography color="text.secondary" sx={{ mt: 1, maxWidth: '60ch' }}>
          {t('landing.learn.lead')}
        </Typography>
        <Box
          component="ol"
          sx={{
            listStyle: 'none',
            m: 0,
            mt: 3.5,
            p: 0,
            display: 'grid',
            gap: 2,
            gridTemplateColumns: 'repeat(auto-fill, minmax(min(100%, 250px), 1fr))',
          }}
        >
          {LEVELS.map((level, position) => (
            <Box
              component="li"
              key={level}
              sx={{ display: 'grid', '&:first-of-type': { gridColumn: { sm: 'span 2' } } }}
            >
              <Cover accent={levelAccent(position)} balloons={false}>
                <Typography variant="body2" sx={{ fontWeight: 600 }}>
                  {t('landing.learn.level', { number: position })}
                </Typography>
                <Typography variant="h3" sx={{ mt: 0.5, fontSize: '1.1875rem' }}>
                  {t(`landing.learn.${level}.title`)}
                </Typography>
                <Typography variant="body2" sx={{ mt: 1 }}>
                  {t(`landing.learn.${level}.topics`)}
                </Typography>
              </Cover>
            </Box>
          ))}
        </Box>
      </Container>

      <Box sx={{ bgcolor: 'background.paper', borderTop: '1px solid', borderColor: 'divider' }}>
        <Container maxWidth="lg" component="section" sx={{ py: { xs: 6, md: 9 } }}>
          <Typography variant="h2" sx={{ fontSize: '1.75rem', mb: 3.5 }}>
            {t('landing.steps.title')}
          </Typography>
          <Box
            component="ol"
            sx={{
              listStyle: 'none',
              m: 0,
              p: 0,
              display: 'grid',
              gap: 4,
              gridTemplateColumns: 'repeat(auto-fit, minmax(min(100%, 230px), 1fr))',
            }}
          >
            {STEPS.map((step, index) => (
              <Box component="li" key={step}>
                <Balloon position={[3, 7, 5, 4][index]} size={52} label={String(index + 1)} />
                <Typography variant="h3" sx={{ mt: 1.5 }}>
                  {t(`landing.steps.${step}.title`)}
                </Typography>
                <Typography color="text.secondary" sx={{ mt: 0.5 }}>
                  {t(`landing.steps.${step}.body`)}
                </Typography>
              </Box>
            ))}
          </Box>
        </Container>
      </Box>
    </Box>
  )
}
