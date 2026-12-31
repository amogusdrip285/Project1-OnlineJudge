import { createContext, useContext } from 'react'

import type { RegisterRequest, User } from '../api/types'

export interface AuthState {
  user: User | null
  /** The saved token is being checked: don't redirect yet. */
  checking: boolean
  /** The check failed for a reason other than an invalid token (server down). */
  checkError: unknown
  retryCheck: () => void
  signIn: (username: string, password: string) => Promise<void>
  signUp: (form: RegisterRequest) => Promise<void>
  signOut: () => void
}

export const AuthContext = createContext<AuthState | null>(null)

export function useAuth(): AuthState {
  const value = useContext(AuthContext)
  if (!value) throw new Error('useAuth needs <AuthProvider>')
  return value
}

/** The signed-in user. Only for pages behind <RequireAuth>. */
export function useUser(): User {
  const { user } = useAuth()
  if (!user) throw new Error('useUser needs a signed-in user')
  return user
}
