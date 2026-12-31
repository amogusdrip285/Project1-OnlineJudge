import {
  Alert,
  Autocomplete,
  Box,
  Button,
  FormControlLabel,
  MenuItem,
  Stack,
  Switch,
  Tab,
  Tabs,
  TextField,
  Typography,
} from '@mui/material'
import { useMutation, useQueryClient } from '@tanstack/react-query'
import { useState, type FormEvent } from 'react'
import { useTranslation } from 'react-i18next'
import { useNavigate } from 'react-router-dom'

import { admin } from '../../api/endpoints'
import type { AdminProblem, CheckerType, Level } from '../../api/types'
import { useFeedback } from '../../components/feedback'
import { Markdown } from '../../components/Markdown'
import { errorText } from '../../lib/errors'
import { MONO_FONT } from '../../theme/theme'

const EMPTY: Omit<AdminProblem, 'id'> = {
  code: '',
  title: '',
  title_vi: '',
  statement_md: '',
  statement_vi_md: '',
  level: 'easy',
  time_limit_ms: 1000,
  memory_limit_mb: 256,
  checker_type: 'exact',
  float_epsilon: 1e-6,
  tags: [],
  is_practice: false,
}

/** Creates a problem, or edits `problem`. */
export function ProblemForm({ problem }: { problem?: AdminProblem }) {
  const { t } = useTranslation()
  const { toast } = useFeedback()
  const client = useQueryClient()
  const navigate = useNavigate()
  const [form, setForm] = useState(() => {
    const source = problem ?? { ...EMPTY, statement_md: t('admin.statementTemplate') }
    return {
      ...source,
      time_limit_ms: String(source.time_limit_ms),
      memory_limit_mb: String(source.memory_limit_mb),
      float_epsilon: String(source.float_epsilon),
    }
  })
  const [preview, setPreview] = useState(false)
  const [language, setLanguage] = useState<'en' | 'vi'>('en')
  const field = language === 'vi' ? 'statement_vi_md' : 'statement_md'
  const set = (changes: Partial<typeof form>) => setForm((old) => ({ ...old, ...changes }))

  const mutation = useMutation({
    mutationFn: () => {
      const { code, ...fields } = form
      const body = {
        title: fields.title.trim(),
        title_vi: fields.title_vi.trim(),
        statement_md: fields.statement_md,
        statement_vi_md: fields.statement_vi_md.trim() && fields.statement_vi_md,
        level: fields.level,
        time_limit_ms: Number(fields.time_limit_ms),
        memory_limit_mb: Number(fields.memory_limit_mb),
        checker_type: fields.checker_type,
        float_epsilon: Number(fields.float_epsilon),
        tags: fields.tags,
        is_practice: fields.is_practice,
      }
      return problem
        ? admin.updateProblem(problem.id, body)
        : admin.createProblem({ code: code.trim(), ...body })
    },
    onSuccess: (saved) => {
      toast(t(problem ? 'admin.saved' : 'admin.problemCreated'))
      client.setQueryData(['admin', 'problem', saved.id], saved)
      void client.invalidateQueries({ queryKey: ['admin', 'problems'] })
      void client.invalidateQueries({ queryKey: ['practice'] })
      void client.invalidateQueries({ queryKey: ['roadmap'] })
      void client.invalidateQueries({ queryKey: ['contest'] })
      if (!problem) navigate(`/admin/problems/${saved.id}`, { replace: true })
    },
  })
  const submit = (event: FormEvent) => {
    event.preventDefault()
    if (form.statement_md.trim()) mutation.mutate()
    else {
      setPreview(false)
      setLanguage('en')
    }
  }

  const checkers: CheckerType[] = problem ? ['exact', 'float', 'custom'] : ['exact', 'float']
  return (
    <Stack component="form" onSubmit={submit} spacing={3}>
      {mutation.isError && <Alert severity="error">{errorText(mutation.error)}</Alert>}
      <Box sx={{ display: 'grid', gridTemplateColumns: { md: '2fr 1fr' }, gap: 2.5 }}>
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
          disabled={problem !== undefined}
          helperText={t(problem ? 'admin.codeFixed' : 'admin.codeHint')}
          slotProps={{
            formHelperText: { disabled: false },
            htmlInput: { maxLength: 50, pattern: '[A-Za-z0-9_\\-]+', title: t('admin.codeHint') },
          }}
        />
      </Box>
      <TextField
        label={t('admin.titleVi')}
        value={form.title_vi}
        onChange={(event) => set({ title_vi: event.target.value })}
        helperText={t('admin.titleViHint')}
        slotProps={{ htmlInput: { maxLength: 200 } }}
      />
      <Box>
        <Tabs
          value={preview ? 'preview' : language}
          onChange={(_, value: 'en' | 'vi' | 'preview') => {
            setPreview(value === 'preview')
            if (value !== 'preview') setLanguage(value)
          }}
          variant="scrollable"
          sx={{ mb: 1 }}
        >
          <Tab value="en" label={t('admin.statement')} />
          <Tab value="vi" label={t('admin.statementVi')} />
          <Tab value="preview" label={t('admin.preview')} />
        </Tabs>
        {preview ? (
          <Box
            sx={{
              minHeight: 300,
              border: '1px solid',
              borderColor: 'divider',
              borderRadius: 1,
              p: 2.5,
            }}
          >
            <Markdown>{form[field]}</Markdown>
          </Box>
        ) : (
          <TextField
            fullWidth
            multiline
            required={language === 'en'}
            minRows={12}
            maxRows={28}
            value={form[field]}
            onChange={(event) => set({ [field]: event.target.value })}
            helperText={t(language === 'vi' ? 'admin.statementViHint' : 'admin.markdownHint')}
            slotProps={{
              htmlInput: {
                'aria-label': t(language === 'vi' ? 'admin.statementVi' : 'admin.statement'),
                maxLength: 200000,
                sx: { fontFamily: MONO_FONT, fontSize: '0.8125rem' },
              },
            }}
          />
        )}
      </Box>
      <Box
        sx={{ display: 'grid', gridTemplateColumns: { xs: '1fr', sm: '1fr 1fr 1fr' }, gap: 2.5 }}
      >
        <TextField
          select
          label={t('problems.level')}
          value={form.level}
          onChange={(event) => set({ level: event.target.value as Level })}
        >
          {(['easy', 'medium', 'hard'] as const).map((level) => (
            <MenuItem key={level} value={level}>
              {t(`level.${level}`)}
            </MenuItem>
          ))}
        </TextField>
        <TextField
          type="number"
          required
          label={t('admin.timeLimitMs')}
          value={form.time_limit_ms}
          onChange={(event) => set({ time_limit_ms: event.target.value })}
          helperText={t('admin.javaTime')}
          slotProps={{ htmlInput: { min: 100, max: 10000 } }}
        />
        <TextField
          type="number"
          required
          label={t('admin.memoryLimitMb')}
          value={form.memory_limit_mb}
          onChange={(event) => set({ memory_limit_mb: event.target.value })}
          slotProps={{ htmlInput: { min: 16, max: 1024 } }}
        />
        <TextField
          select
          label={t('admin.checker')}
          value={form.checker_type}
          onChange={(event) => set({ checker_type: event.target.value as CheckerType })}
          helperText={t(problem ? `checker.${form.checker_type}Hint` : 'checker.customLater')}
          sx={{ gridColumn: { sm: 'span 2' } }}
        >
          {checkers.map((checker) => (
            <MenuItem key={checker} value={checker}>
              {t(`checker.${checker}`)}
            </MenuItem>
          ))}
        </TextField>
        {form.checker_type === 'float' && (
          <TextField
            label={t('admin.epsilon')}
            required
            value={form.float_epsilon}
            onChange={(event) => set({ float_epsilon: event.target.value })}
            error={!(Number(form.float_epsilon) >= 1e-12 && Number(form.float_epsilon) <= 1)}
          />
        )}
      </Box>
      <Autocomplete
        multiple
        freeSolo
        options={[] as string[]}
        value={form.tags}
        onChange={(_, value) =>
          set({
            tags: [...new Set(value.map((tag) => tag.trim().toLowerCase()).filter(Boolean))].slice(
              0,
              10,
            ),
          })
        }
        renderInput={(props) => (
          <TextField {...props} label={t('admin.tags')} helperText={t('admin.tagsHint')} />
        )}
      />
      <Box>
        <FormControlLabel
          control={
            <Switch
              checked={form.is_practice}
              onChange={(_, checked) => set({ is_practice: checked })}
            />
          }
          label={t('admin.inPractice')}
        />
        <Typography variant="body2" color="text.secondary" sx={{ ml: 6 }}>
          {t('admin.inPracticeHint')}
        </Typography>
      </Box>
      <Box>
        <Button type="submit" variant="contained" loading={mutation.isPending}>
          {t(problem ? 'actions.save' : 'admin.createProblem')}
        </Button>
      </Box>
    </Stack>
  )
}
