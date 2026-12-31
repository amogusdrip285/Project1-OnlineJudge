import { Alert, Button, Link, TextField } from '@mui/material'
import { useRef, useState, type ChangeEvent, type FormEvent } from 'react'
import { useTranslation } from 'react-i18next'
import { Navigate, Link as RouterLink, useNavigate, useSearchParams } from 'react-router-dom'

import { useAuth } from '../auth/AuthContext'
import { PasswordField } from '../components/PasswordField'
import { AuthLayout } from '../layout/AuthLayout'
import { errorText, hasCode } from '../lib/errors'
import { useTitle } from '../lib/hooks'
import {
  checkRegistration,
  MIN_PASSWORD,
  type FieldErrors,
  type RegisterField,
} from '../lib/registration'
import { safeNext, withNext } from '../lib/safeNext'

const FIELDS: RegisterField[] = ['full_name', 'username', 'email', 'password']
/** Answers of the API that belong to one field. */
const FIELD_OF_CODE: Record<string, RegisterField> = {
  USERNAME_TAKEN: 'username',
  EMAIL_TAKEN: 'email',
  EMAIL_INVALID: 'email',
}

export function RegisterPage() {
  const { t } = useTranslation()
  const { user, signUp } = useAuth()
  const [params] = useSearchParams()
  const navigate = useNavigate()
  const [form, setForm] = useState({ full_name: '', username: '', email: '', password: '' })
  const [errors, setErrors] = useState<FieldErrors>({})
  const [failure, setFailure] = useState<string | null>(null)
  const [busy, setBusy] = useState(false)
  const inputs = useRef<Partial<Record<RegisterField, HTMLInputElement | null>>>({})
  useTitle(t('register.title'))

  const next = safeNext(params.get('next'))
  if (user) return <Navigate to={next} replace />

  const showErrors = (found: FieldErrors) => {
    setErrors(found)
    const first = FIELDS.find((name) => found[name])
    if (first) inputs.current[first]?.focus()
  }

  const submit = async (event: FormEvent) => {
    event.preventDefault()
    setFailure(null)
    const found = checkRegistration(form)
    showErrors(found)
    if (Object.keys(found).length > 0) return
    setBusy(true)
    try {
      await signUp({
        ...form,
        full_name: form.full_name.trim(),
        username: form.username.trim(),
        email: form.email.trim(),
      })
      navigate(next, { replace: true })
    } catch (reason) {
      const code = Object.keys(FIELD_OF_CODE).find((item) => hasCode(reason, item))
      if (code) showErrors({ [FIELD_OF_CODE[code]]: `errors.${code}` })
      else setFailure(errorText(reason))
      setBusy(false)
    }
  }

  const field = (name: RegisterField, hint?: string) => {
    const problem = errors[name]
    return {
      value: form[name],
      onChange: (event: ChangeEvent<HTMLInputElement | HTMLTextAreaElement>) => {
        setForm({ ...form, [name]: event.target.value })
        setErrors({ ...errors, [name]: undefined })
      },
      inputRef: (element: HTMLInputElement | null) => {
        inputs.current[name] = element
      },
      error: problem !== undefined,
      helperText: problem ? t(problem, { count: MIN_PASSWORD }) : hint,
    }
  }

  return (
    <AuthLayout
      title={t('register.title')}
      hint={t('register.hint')}
      onSubmit={(event) => void submit(event)}
      footer={
        <>
          {t('register.haveAccount')}{' '}
          <Link component={RouterLink} to={withNext('/login', next)}>
            {t('login.action')}
          </Link>
        </>
      }
    >
      {failure && <Alert severity="error">{failure}</Alert>}
      <TextField
        size="medium"
        label={t('register.fullName')}
        autoComplete="name"
        autoFocus
        {...field('full_name')}
        slotProps={{ htmlInput: { maxLength: 200 } }}
      />
      <TextField
        size="medium"
        label={t('login.username')}
        autoComplete="username"
        {...field('username', t('register.usernameHint'))}
        slotProps={{ htmlInput: { maxLength: 50, autoCapitalize: 'none', spellCheck: false } }}
      />
      <TextField
        size="medium"
        label={t('register.email')}
        autoComplete="email"
        {...field('email', t('register.emailHint'))}
        slotProps={{
          htmlInput: {
            maxLength: 254,
            inputMode: 'email',
            autoCapitalize: 'none',
            spellCheck: false,
          },
        }}
      />
      <PasswordField
        label={t('login.password')}
        autoComplete="new-password"
        required={false}
        {...field('password', t('register.passwordRule', { count: MIN_PASSWORD }))}
      />
      <Button type="submit" variant="contained" size="large" loading={busy}>
        {t('register.action')}
      </Button>
    </AuthLayout>
  )
}
