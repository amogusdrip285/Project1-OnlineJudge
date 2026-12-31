import { Box, CircularProgress } from '@mui/material'
import { Navigate, Outlet, useLocation } from 'react-router-dom'

import { ErrorState } from '../components/states'
import { NotFoundPage } from '../pages/NotFoundPage'
import { useAuth } from './AuthContext'

export function RequireAuth() {
  const { user, checking, checkError, retryCheck } = useAuth()
  const location = useLocation()
  if (checking) {
    return (
      <Box sx={{ display: 'grid', placeItems: 'center', minHeight: '100vh' }}>
        <CircularProgress />
      </Box>
    )
  }
  if (checkError) {
    return (
      <Box sx={{ display: 'grid', placeItems: 'center', minHeight: '100vh' }}>
        <ErrorState error={checkError} onRetry={retryCheck} />
      </Box>
    )
  }
  if (!user) {
    const next = encodeURIComponent(location.pathname + location.search)
    return <Navigate to={`/login?next=${next}`} replace />
  }
  return <Outlet />
}

/** The API enforces this too (403); here it only avoids showing pages that can't work. */
export function RequireAdmin() {
  return useAuth().user?.role === 'admin' ? <Outlet /> : <NotFoundPage />
}
