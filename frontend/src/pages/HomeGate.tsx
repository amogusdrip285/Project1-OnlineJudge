import { Outlet } from 'react-router-dom'

import { useAuth } from '../auth/AuthContext'
import { LandingPage } from './LandingPage'

/** "/" is the public front page for visitors and the student's home once signed in. */
export function HomeGate() {
  const { user, checking, checkError } = useAuth()
  return !user && !checking && !checkError ? <LandingPage /> : <Outlet />
}
