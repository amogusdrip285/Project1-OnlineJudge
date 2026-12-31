import type { RegisterRequest } from '../api/types'

export const MIN_PASSWORD = 6
const MAX_PASSWORD_BYTES = 72 // bcrypt ignores the rest, so the API refuses longer ones

const USERNAME = /^[A-Za-z0-9_.-]{3,50}$/
// The same form as backend/app/emails.py.
const ATOM = "[a-z0-9!#$%&'*+/=?^_`{|}~-]+"
const EMAIL = new RegExp(
  `^(?=.{1,254}$)(?=[^@]{1,64}@)${ATOM}(?:\\.${ATOM})*@` +
    '(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\\.)+(?:[a-z]{2,63}|xn--[a-z0-9-]{1,59})$',
  'i',
)

export type RegisterField = keyof RegisterRequest
export type FieldErrors = Partial<Record<RegisterField, string>>

/** Translation keys of what is wrong, per field; empty when the form can be sent. */
export function checkRegistration(form: RegisterRequest): FieldErrors {
  const errors: FieldErrors = {}
  if (!form.full_name.trim()) errors.full_name = 'register.nameNeeded'
  if (!USERNAME.test(form.username.trim())) errors.username = 'register.usernameRule'
  if (!EMAIL.test(form.email.trim())) errors.email = 'errors.EMAIL_INVALID'
  if (form.password.length < MIN_PASSWORD) errors.password = 'register.passwordRule'
  else if (new TextEncoder().encode(form.password).length > MAX_PASSWORD_BYTES) {
    errors.password = 'register.passwordTooLong'
  }
  return errors
}
