import { useQuery, useQueryClient } from '@tanstack/react-query'
import { useCallback, useEffect, useMemo, useState, type ReactNode } from 'react'

import { setUnauthorizedHandler, TOKEN_KEY } from '../api/client'
import { getMe, login, register } from '../api/endpoints'
import type { LoginResponse, RegisterRequest, User } from '../api/types'
import { AuthContext } from './AuthContext'

const ME_KEY = ['me']

export function AuthProvider({ children }: { children: ReactNode }) {
  const client = useQueryClient()
  const [token, setToken] = useState(() => localStorage.getItem(TOKEN_KEY))

  const me = useQuery({
    queryKey: ME_KEY,
    queryFn: ({ signal }) => getMe(signal),
    enabled: token !== null,
    staleTime: Infinity,
  })
  const { refetch } = me

  const signOut = useCallback(() => {
    localStorage.removeItem(TOKEN_KEY)
    setToken(null)
    client.clear() // the next user of this browser must not see cached data
  }, [client])

  const start = useCallback(
    (result: LoginResponse) => {
      localStorage.setItem(TOKEN_KEY, result.token)
      client.clear()
      client.setQueryData<User>(ME_KEY, result.user)
      setToken(result.token)
    },
    [client],
  )
  const signIn = useCallback(
    async (username: string, password: string) => start(await login(username, password)),
    [start],
  )
  const signUp = useCallback(async (form: RegisterRequest) => start(await register(form)), [start])

  useEffect(() => {
    setUnauthorizedHandler(signOut)
    // Signing out (or in as someone else) in another tab applies here too.
    const onStorage = (event: StorageEvent) => {
      if (event.key !== TOKEN_KEY) return
      client.clear()
      setToken(event.newValue)
    }
    window.addEventListener('storage', onStorage)
    return () => {
      setUnauthorizedHandler(() => {})
      window.removeEventListener('storage', onStorage)
    }
  }, [client, signOut])

  const value = useMemo(
    () => ({
      user: token ? (me.data ?? null) : null,
      checking: token !== null && me.isPending,
      checkError: token !== null && !me.data ? me.error : null,
      retryCheck: () => void refetch(),
      signIn,
      signUp,
      signOut,
    }),
    [token, me.data, me.isPending, me.error, refetch, signIn, signUp, signOut],
  )
  return <AuthContext.Provider value={value}>{children}</AuthContext.Provider>
}
