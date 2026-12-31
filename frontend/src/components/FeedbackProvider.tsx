import {
  Alert,
  Button,
  Dialog,
  DialogActions,
  DialogContent,
  DialogTitle,
  Snackbar,
} from '@mui/material'
import { useCallback, useMemo, useState, type ReactNode } from 'react'
import { useTranslation } from 'react-i18next'

import { errorText } from '../lib/errors'
import { FeedbackContext, type ConfirmOptions, type Severity } from './feedback'

interface Toast {
  id: number
  message: string
  severity: Severity
}

export function FeedbackProvider({ children }: { children: ReactNode }) {
  const { t } = useTranslation()
  const [toast, setToast] = useState<Toast | null>(null)
  const [open, setOpen] = useState(false)
  const [question, setQuestion] = useState<
    (ConfirmOptions & { answer: (yes: boolean) => void }) | null
  >(null)
  const [asking, setAsking] = useState(false)

  const show = useCallback((message: string, severity: Severity = 'success') => {
    setToast({ id: Date.now(), message, severity })
    setOpen(true)
  }, [])

  const confirm = useCallback(
    (options: ConfirmOptions) =>
      new Promise<boolean>((resolve) => {
        setQuestion({ ...options, answer: resolve })
        setAsking(true)
      }),
    [],
  )

  const value = useMemo(
    () => ({
      toast: show,
      toastError: (error: unknown) => show(errorText(error), 'error'),
      confirm,
    }),
    [show, confirm],
  )

  const answer = (yes: boolean) => {
    question?.answer(yes)
    setAsking(false)
  }

  return (
    <FeedbackContext.Provider value={value}>
      {children}
      <Snackbar
        key={toast?.id}
        open={open}
        autoHideDuration={toast?.severity === 'error' ? 8000 : 4000}
        onClose={(_, reason) => reason !== 'clickaway' && setOpen(false)}
        anchorOrigin={{ vertical: 'bottom', horizontal: 'center' }}
      >
        <Alert severity={toast?.severity} variant="filled" onClose={() => setOpen(false)}>
          {toast?.message}
        </Alert>
      </Snackbar>
      <Dialog open={asking} onClose={() => answer(false)} maxWidth="xs" fullWidth>
        <DialogTitle>{question?.title}</DialogTitle>
        <DialogContent>{question?.body}</DialogContent>
        <DialogActions sx={{ px: 3, pb: 2.5 }}>
          <Button onClick={() => answer(false)}>{t('actions.cancel')}</Button>
          <Button
            variant="contained"
            color={question?.danger ? 'error' : 'primary'}
            onClick={() => answer(true)}
            autoFocus
          >
            {question?.action}
          </Button>
        </DialogActions>
      </Dialog>
    </FeedbackContext.Provider>
  )
}
