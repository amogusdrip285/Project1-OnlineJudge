import EmojiEventsOutlined from '@mui/icons-material/EmojiEventsOutlined'
import ExtensionOutlined from '@mui/icons-material/ExtensionOutlined'
import HistoryRounded from '@mui/icons-material/HistoryRounded'
import GroupOutlined from '@mui/icons-material/GroupOutlined'
import HomeOutlined from '@mui/icons-material/HomeOutlined'
import MenuRounded from '@mui/icons-material/MenuRounded'
import RouteOutlined from '@mui/icons-material/RouteOutlined'
import SettingsOutlined from '@mui/icons-material/SettingsOutlined'
import SchoolOutlined from '@mui/icons-material/SchoolOutlined'
import {
  Box,
  Drawer,
  IconButton,
  LinearProgress,
  List,
  ListItemButton,
  ListItemIcon,
  ListItemText,
  Typography,
  useMediaQuery,
  useTheme,
} from '@mui/material'
import { Suspense, useState, type ReactNode } from 'react'
import { useTranslation } from 'react-i18next'
import { NavLink, Outlet, useLocation, useMatch } from 'react-router-dom'

import { useUser } from '../auth/AuthContext'
import { ErrorBoundary } from '../components/ErrorBoundary'
import type { AccentName } from '../theme/palette'
import { Logo } from './Logo'
import { LanguageToggle, ThemeToggle } from './Preferences'
import { UserMenu } from './UserMenu'

const SIDEBAR_WIDTH = 236
const BAR_HEIGHT = 60

function NavItem({
  accent,
  to,
  icon,
  label,
  end,
}: {
  accent: AccentName
  to: string
  icon: ReactNode
  label: string
  end?: boolean
}) {
  return (
    <ListItemButton
      component={NavLink}
      to={to}
      end={end}
      sx={{
        borderRadius: 1.5,
        mb: 0.5,
        px: 1.25,
        py: 0.75,
        color: 'text.secondary',
        '&.active': { bgcolor: `accent.${accent}.soft`, color: 'text.primary' },
      }}
    >
      <ListItemIcon
        sx={{
          minWidth: 0,
          mr: 1.5,
          width: 32,
          height: 32,
          display: 'grid',
          placeItems: 'center',
          borderRadius: '9px',
          bgcolor: `accent.${accent}.solid`,
          color: '#fff',
          '& svg': { fontSize: 20 },
        }}
      >
        {icon}
      </ListItemIcon>
      <ListItemText slotProps={{ primary: { sx: { fontSize: '0.9375rem', fontWeight: 600 } } }}>
        {label}
      </ListItemText>
    </ListItemButton>
  )
}

function Navigation() {
  const { t } = useTranslation()
  const { role } = useUser()
  return (
    <Box component="nav" aria-label={t('nav.main')} sx={{ p: 1.5 }}>
      <List component="div" disablePadding>
        <NavItem accent="blue" to="/" end icon={<HomeOutlined />} label={t('nav.home')} />
        <NavItem
          accent="orange"
          to="/contests"
          icon={<EmojiEventsOutlined />}
          label={t('nav.contests')}
        />
        <NavItem accent="purple" to="/roadmap" icon={<RouteOutlined />} label={t('nav.roadmap')} />
        <NavItem
          accent="green"
          to="/practice"
          icon={<SchoolOutlined />}
          label={t('nav.practice')}
        />
        <NavItem
          accent="pink"
          to="/submissions"
          icon={<HistoryRounded />}
          label={t('nav.submissions')}
        />
      </List>
      {role === 'admin' && (
        <>
          <Typography variant="body2" color="text.secondary" sx={{ px: 2, pt: 3, pb: 1 }}>
            {t('nav.manage')}
          </Typography>
          <List component="div" disablePadding>
            <NavItem
              accent="orange"
              to="/admin/contests"
              icon={<SettingsOutlined />}
              label={t('nav.adminContests')}
            />
            <NavItem
              accent="teal"
              to="/admin/problems"
              icon={<ExtensionOutlined />}
              label={t('nav.adminProblems')}
            />
            <NavItem
              accent="pink"
              to="/admin/users"
              icon={<GroupOutlined />}
              label={t('nav.adminUsers')}
            />
          </List>
        </>
      )}
    </Box>
  )
}

export function AppLayout() {
  const { t } = useTranslation()
  const { pathname } = useLocation()
  const theme = useTheme()
  const wide = useMediaQuery(theme.breakpoints.up('md'))
  // Solving needs the whole width: the sidebar moves behind the menu button there.
  const solving = useMatch('/contests/:contestId/problems/:problemId') !== null
  const docked = wide && !solving
  const [openedAt, setOpenedAt] = useState<string | null>(null)
  const open = openedAt === pathname // following a link closes the drawer

  return (
    <Box sx={{ minHeight: '100vh', display: 'flex', flexDirection: 'column' }}>
      <Box
        component="a"
        href="#main"
        sx={{
          position: 'absolute',
          left: 8,
          top: -60,
          zIndex: 'tooltip',
          bgcolor: 'background.paper',
          p: 1.5,
          borderRadius: 1,
          '&:focus': { top: 8 },
        }}
      >
        {t('nav.skip')}
      </Box>
      <Box
        component="header"
        sx={{
          position: 'sticky',
          top: 0,
          zIndex: 'appBar',
          height: BAR_HEIGHT,
          px: { xs: 1.5, md: 2.5 },
          display: 'flex',
          alignItems: 'center',
          gap: { xs: 0.5, sm: 1 },
          bgcolor: 'background.paper',
          borderBottom: '1px solid',
          borderColor: 'divider',
        }}
      >
        {!docked && (
          <IconButton
            aria-label={t('nav.openMenu')}
            onClick={() => setOpenedAt(pathname)}
            edge="start"
          >
            <MenuRounded />
          </IconButton>
        )}
        <Logo />
        <Box sx={{ flex: 1 }} />
        <Box sx={{ display: { xs: 'none', sm: 'block' } }}>
          <LanguageToggle />
        </Box>
        <ThemeToggle />
        <UserMenu />
      </Box>

      <Drawer
        open={open && !docked}
        onClose={() => setOpenedAt(null)}
        slotProps={{ paper: { sx: { width: SIDEBAR_WIDTH + 24 } } }}
      >
        <Box sx={{ px: 2.5, height: BAR_HEIGHT, display: 'flex', alignItems: 'center' }}>
          <Logo />
        </Box>
        <Navigation />
        <Box sx={{ display: { sm: 'none' }, px: 1.5 }}>
          <LanguageToggle />
        </Box>
      </Drawer>

      <Box sx={{ display: 'flex', flex: 1, minHeight: 0 }}>
        {docked && (
          <Box sx={{ width: SIDEBAR_WIDTH, flexShrink: 0 }}>
            <Box sx={{ position: 'sticky', top: BAR_HEIGHT }}>
              <Navigation />
            </Box>
          </Box>
        )}
        <Box
          component="main"
          id="main"
          tabIndex={-1}
          sx={{
            flex: 1,
            minWidth: 0,
            outline: 'none',
            ...(solving
              ? {}
              : { px: { xs: 2, md: 4 }, py: { xs: 2.5, md: 4 }, maxWidth: 1240, mx: 'auto' }),
          }}
        >
          <ErrorBoundary key={pathname}>
            <Suspense fallback={<LinearProgress />}>
              <Outlet />
            </Suspense>
          </ErrorBoundary>
        </Box>
      </Box>
    </Box>
  )
}
