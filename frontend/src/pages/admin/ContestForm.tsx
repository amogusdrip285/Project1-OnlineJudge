import {
  Alert,
  Box,
  Button,
  FormControlLabel,
  Stack,
  Switch,
  TextField,
  Typography,
} from '@mui/material'
import { useMutation, useQueryClient } from '@tanstack/react-query'
import { useState, type FormEvent } from 'react'
import { useTranslation } from 'react-i18next'
import { useNavigate } from 'react-router-dom'

import { admin } from '../../api/endpoints'
import type { AdminContest } from '../../api/types'
import { useFeedback } from '../../components/feedback'
import { errorText } from '../../lib/errors'
import { fromLocalInput, toLocalInput } from '../../lib/format'

const CODE_PATTERN = '[A-Za-z0-9_\\-]+'

/** Creates a contest, or edits `contest`. */
export function ContestForm({ contest }: { contest?: AdminContest }) {
  const { t } = useTranslation()
  const { toast } = useFeedback()
  const client = useQueryClient()
  const navigate = useNavigate()
  const [form, setForm] = useState({
    code: contest?.code ?? '',
    title: contest?.title ?? '',
    description: contest?.description ?? '',
    start: toLocalInput(contest?.start_time ?? null),
    end: toLocalInput(contest?.end_time ?? null),
    is_public: contest?.is_public ?? true,
    show_leaderboard: contest?.show_leaderboard ?? true,
  })
  const set = (changes: Partial<typeof form>) => setForm((old) => ({ ...old, ...changes }))
  const badRange = form.start !== '' && form.end !== '' && form.end <= form.start

  const mutation = useMutation({
    mutationFn: () => {
      const body = {
        title: form.title.trim(),
        description: form.description,
        start_time: fromLocalInput(form.start),
        end_time: fromLocalInput(form.end),
        is_public: form.is_public,
        show_leaderboard: form.show_leaderboard,
      }
      return contest
        ? admin.updateContest(contest.id, body)
        : admin.createContest({ code: form.code.trim(), ...body })
    },
    onSuccess: (saved) => {
      toast(t(contest ? 'admin.saved' : 'admin.contestCreated'))
      client.setQueryData(['admin', 'contest', saved.id], saved)
      void client.invalidateQueries({ queryKey: ['contests'] })
      void client.invalidateQueries({ queryKey: ['contest', saved.id] })
      if (!contest) navigate(`/admin/contests/${saved.id}?tab=problems`, { replace: true })
    },
  })
  const submit = (event: FormEvent) => {
    event.preventDefault()
    if (!badRange) mutation.mutate()
  }

  return (
    <Stack component="form" onSubmit={submit} spacing={3} sx={{ maxWidth: 720 }}>
      {mutation.isError && <Alert severity="error">{errorText(mutation.error)}</Alert>}
      <TextField
        label={t('admin.title')}
        value={form.title}
        onChange={(event) => set({ title: event.target.value })}
        required
        slotProps={{ htmlInput: { maxLength: 200 } }}
      />
      <TextField
        label={t('admin.code')}
        value={form.code}
        onChange={(event) => set({ code: event.target.value })}
        required
        disabled={contest !== undefined}
        helperText={t(contest ? 'admin.codeFixed' : 'admin.codeHint')}
        slotProps={{
          formHelperText: { disabled: false },
          htmlInput: { maxLength: 50, pattern: CODE_PATTERN, title: t('admin.codeHint') },
        }}
      />
      <TextField
        label={t('admin.description')}
        value={form.description}
        onChange={(event) => set({ description: event.target.value })}
        multiline
        minRows={3}
        maxRows={12}
        helperText={t('admin.markdownHint')}
        slotProps={{ htmlInput: { maxLength: 20000 } }}
      />
      <Stack direction={{ xs: 'column', sm: 'row' }} spacing={2}>
        <TextField
          fullWidth
          type="datetime-local"
          label={t('admin.starts')}
          value={form.start}
          onChange={(event) => set({ start: event.target.value })}
          helperText={t('admin.startHint')}
          slotProps={{ inputLabel: { shrink: true } }}
        />
        <TextField
          fullWidth
          type="datetime-local"
          label={t('admin.ends')}
          value={form.end}
          onChange={(event) => set({ end: event.target.value })}
          error={badRange}
          helperText={t(badRange ? 'admin.badRange' : 'admin.endHint')}
          slotProps={{ inputLabel: { shrink: true } }}
        />
      </Stack>
      <Box>
        <FormControlLabel
          control={
            <Switch
              checked={form.is_public}
              onChange={(_, checked) => set({ is_public: checked })}
            />
          }
          label={t('admin.public')}
        />
        <Typography variant="body2" color="text.secondary" sx={{ ml: 6 }}>
          {t(form.is_public ? 'admin.publicHint' : 'admin.privateHint')}
        </Typography>
        <FormControlLabel
          sx={{ mt: 1 }}
          control={
            <Switch
              checked={form.show_leaderboard}
              onChange={(_, checked) => set({ show_leaderboard: checked })}
            />
          }
          label={t('admin.showLeaderboard')}
        />
      </Box>
      <Box>
        <Button type="submit" variant="contained" loading={mutation.isPending}>
          {t(contest ? 'actions.save' : 'admin.createContest')}
        </Button>
      </Box>
    </Stack>
  )
}
