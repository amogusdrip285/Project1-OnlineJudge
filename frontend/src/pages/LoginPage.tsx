import { Alert, Button, Link, TextField } from '@mui/material'
import { useState, type FormEvent } from 'react'
import { useTranslation } from 'react-i18next'
import { Navigate, Link as RouterLink, useNavigate, useSearchParams } from 'react-router-dom'

import { ApiError } from '../api/client'
import { useAuth } from '../auth/AuthContext'
import { PasswordField } from '../components/PasswordField'
import { AuthLayout } from '../layout/AuthLayout'
import { errorText } from '../lib/errors'
import { useTitle } from '../lib/hooks'
import { safeNext, withNext } from '../lib/safeNext'

export function LoginPage() {
  const { t } = useTranslation()
  const { user, signIn } = useAuth()
  const [params] = useSearchParams()
  const navigate = useNavigate()
  const [username, setUsername] = useState('')
  const [password, setPassword] = useState('')
  const [busy, setBusy] = useState(false)
  const [error, setError] = useState<string | null>(null)
  useTitle(t('login.title'))

  const next = safeNext(params.get('next'))
  if (user) return <Navigate to={next} replace />

  const submit = async (event: FormEvent) => {
    event.preventDefault()
    setBusy(true)
    setError(null)
    try {
      await signIn(username.trim(), password)
      navigate(next, { replace: true })
    } catch (reason) {
      const wrong = reason instanceof ApiError && reason.status === 401
      setError(wrong ? t('login.wrong') : errorText(reason))
      setBusy(false)
    }
  }

  return (
    <AuthLayout
      title={t('login.title')}
      hint={t('login.hint')}
      onSubmit={(event) => void submit(event)}
      footer={
        <>
          {t('login.noAccount')}{' '}
          <Link component={RouterLink} to={withNext('/register', next)}>
            {t('register.action')}
          </Link>
        </>
      }
    >
      {error && <Alert severity="error">{error}</Alert>}
      <TextField
        size="medium"
        label={t('login.username')}
        value={username}
        onChange={(event) => setUsername(event.target.value)}
        autoComplete="username"
        autoFocus
        required
        slotProps={{
          inputLabel: { required: false },
          htmlInput: { maxLength: 50, autoCapitalize: 'none', spellCheck: false },
        }}
      />
      <PasswordField
        label={t('login.password')}
        value={password}
        onChange={(event) => setPassword(event.target.value)}
        autoComplete="current-password"
      />
      <Button type="submit" variant="contained" size="large" loading={busy}>
        {t('login.action')}
      </Button>
    </AuthLayout>
  )
}
