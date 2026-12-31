import { Alert, Box, Button, Stack, TextField, Typography } from '@mui/material'
import { useMutation, useQuery } from '@tanstack/react-query'
import { useState, type FormEvent } from 'react'
import { useTranslation } from 'react-i18next'

import { ApiError } from '../api/client'
import { changePassword } from '../api/endpoints'
import { statsQuery } from '../api/queries'
import type { SubmissionStatus } from '../api/types'
import { useUser } from '../auth/AuthContext'
import { ActivityHeatmap } from '../components/ActivityHeatmap'
import { StatusBadge } from '../components/badges'
import { CountBars } from '../components/CountBars'
import { useFeedback } from '../components/feedback'
import { PageHeader, Sheet } from '../components/lists'
import { ErrorState, ListSkeleton } from '../components/states'
import { errorText } from '../lib/errors'
import { formatNumber } from '../lib/format'
import { useTitle } from '../lib/hooks'
import { languageLabel } from '../lib/languages'
import { MIN_PASSWORD } from '../lib/registration'
import { statusColor } from '../lib/verdicts'

function PasswordForm() {
  const { t } = useTranslation()
  const { toast } = useFeedback()
  const user = useUser()
  const [current, setCurrent] = useState('')
  const [next, setNext] = useState('')
  const [repeat, setRepeat] = useState('')
  const mutation = useMutation({
    mutationFn: () => changePassword(current, next),
    onSuccess: () => {
      toast(t('password.changed'))
      setCurrent('')
      setNext('')
      setRepeat('')
    },
  })
  const mismatch = repeat !== '' && repeat !== next
  const tooShort = next !== '' && next.length < MIN_PASSWORD
  const wrongCurrent =
    mutation.error instanceof ApiError && mutation.error.message.startsWith('old_password')

  const submit = (event: FormEvent) => {
    event.preventDefault()
    if (!mismatch && !tooShort) mutation.mutate()
  }
  const field = {
    type: 'password',
    required: true,
    size: 'medium',
    slotProps: { inputLabel: { required: false } },
  } as const

  return (
    <Stack component="form" onSubmit={submit} spacing={2.5} useFlexGap sx={{ maxWidth: 380 }}>
      {mutation.isError && (
        <Alert severity="error">
          {wrongCurrent ? t('password.wrongCurrent') : errorText(mutation.error)}
        </Alert>
      )}
      {/* Lets password managers update the right account. */}
      <input
        type="text"
        name="username"
        autoComplete="username"
        value={user.username}
        readOnly
        hidden
      />
      <TextField
        {...field}
        label={t('password.current')}
        autoComplete="current-password"
        value={current}
        onChange={(event) => setCurrent(event.target.value)}
      />
      <TextField
        {...field}
        label={t('password.new')}
        autoComplete="new-password"
        value={next}
        onChange={(event) => setNext(event.target.value)}
        error={tooShort}
        helperText={t('password.rule', { count: MIN_PASSWORD })}
      />
      <TextField
        {...field}
        label={t('password.repeat')}
        autoComplete="new-password"
        value={repeat}
        onChange={(event) => setRepeat(event.target.value)}
        error={mismatch}
        helperText={mismatch && t('password.mismatch')}
      />
      <Box>
        <Button type="submit" variant="contained" loading={mutation.isPending}>
          {t('password.action')}
        </Button>
      </Box>
    </Stack>
  )
}

export function ProfilePage() {
  const { t, i18n } = useTranslation()
  const user = useUser()
  const stats = useQuery(statsQuery)
  useTitle(t('nav.profile'))
  const byCount = <Key extends string>(counts: Partial<Record<Key, number>>) =>
    (Object.entries(counts) as [Key, number][]).sort((a, b) => b[1] - a[1])

  return (
    <>
      <PageHeader accent="pink" title={user.full_name} description={user.username} />
      {stats.isPending && <ListSkeleton rows={3} height={160} />}
      {stats.isError && <ErrorState error={stats.error} onRetry={() => void stats.refetch()} />}
      {stats.data && (
        <Stack spacing={3}>
          <Typography>
            {t('home.progress', {
              solved: formatNumber(stats.data.solved_count, i18n.language),
              submissions: formatNumber(stats.data.submission_count, i18n.language),
            })}
          </Typography>
          <Box
            sx={{
              display: 'grid',
              gridTemplateColumns: { sm: 'auto 1fr', xl: 'auto 1fr 1fr' },
              gap: 3,
            }}
          >
            <Sheet>
              <Typography variant="h2" sx={{ mb: 0.5 }}>
                {t('profile.activity')}
              </Typography>
              <ActivityHeatmap activity={stats.data.activity} />
            </Sheet>
            {stats.data.submission_count > 0 && (
              <Box
                sx={{
                  display: 'flex',
                  flexDirection: { xs: 'column', xl: 'row' },
                  gap: 3,
                  gridColumn: { xl: 'span 2' },
                  '& > *': { flex: '1 1 auto' },
                }}
              >
                <Sheet>
                  <Typography variant="h2" sx={{ mb: 2 }}>
                    {t('profile.byVerdict')}
                  </Typography>
                  <CountBars
                    rows={byCount(stats.data.by_verdict).map(([status, count]) => ({
                      key: status,
                      label: <StatusBadge status={status as SubmissionStatus} />,
                      count,
                      color: statusColor(status as SubmissionStatus),
                    }))}
                  />
                </Sheet>
                <Sheet>
                  <Typography variant="h2" sx={{ mb: 2 }}>
                    {t('profile.byLanguage')}
                  </Typography>
                  <CountBars
                    rows={byCount(stats.data.by_language).map(([language, count]) => ({
                      key: language,
                      label: languageLabel(language),
                      count,
                    }))}
                  />
                </Sheet>
              </Box>
            )}
          </Box>
        </Stack>
      )}
      <Box component="section" sx={{ mt: 3 }}>
        <Sheet>
          <Typography variant="h2" sx={{ mb: 2.5 }}>
            {t('password.title')}
          </Typography>
          <PasswordForm />
        </Sheet>
      </Box>
    </>
  )
}
