import { createContext, useContext, type ReactNode } from 'react'

export type Severity = 'success' | 'info' | 'warning' | 'error'

export interface ConfirmOptions {
  title: string
  body: ReactNode
  action: string
  danger?: boolean
}

export interface Feedback {
  toast: (message: string, severity?: Severity) => void
  toastError: (error: unknown) => void
  confirm: (options: ConfirmOptions) => Promise<boolean>
}

export const FeedbackContext = createContext<Feedback | null>(null)

export function useFeedback(): Feedback {
  const value = useContext(FeedbackContext)
  if (!value) throw new Error('useFeedback needs <FeedbackProvider>')
  return value
}
