import HistoryRounded from '@mui/icons-material/HistoryRounded'
import MoreVertRounded from '@mui/icons-material/MoreVertRounded'
import PlayArrowRounded from '@mui/icons-material/PlayArrowRounded'
import RestartAltRounded from '@mui/icons-material/RestartAltRounded'
import {
  Alert,
  Box,
  Button,
  IconButton,
  ListItemIcon,
  Menu,
  MenuItem,
  Select,
  Stack,
  Tab,
  Tabs,
  Tooltip,
  Typography,
} from '@mui/material'
import { useMutation, useQueryClient } from '@tanstack/react-query'
import { useEffect, useState } from 'react'
import { flushSync } from 'react-dom'
import { useTranslation } from 'react-i18next'
import { Link } from 'react-router-dom'

import { getSubmission, listSubmissions, runCode, submitCode } from '../../api/endpoints'
import { isJudging, useRun, useSubmission } from '../../api/queries'
import type { Language, ProblemDetail } from '../../api/types'
import { useUser } from '../../auth/AuthContext'
import { BalloonRelease } from '../../components/BalloonRelease'
import { CodeEditor } from '../../components/CodeEditor'
import { useFeedback } from '../../components/feedback'
import { ErrorState } from '../../components/states'
import { SubmissionResult } from '../../components/SubmissionResult'
import { JudgingStrip } from '../../components/TestStrip'
import { clearDraft, loadDraft, saveDraft, type DraftKey } from '../../lib/drafts'
import { retrySeconds } from '../../lib/errors'
import { useEvent } from '../../lib/hooks'
import {
  LANGUAGES,
  languageLabel,
  preferredLanguage,
  savePreferredLanguage,
} from '../../lib/languages'
import { RunPanel } from './RunPanel'

const AUTOSAVE_MS = 2000
type Action = 'run' | 'submit'

/** Counts down after "please wait N s" (429). */
function useCooldown() {
  const [seconds, setSeconds] = useState(0)
  useEffect(() => {
    if (seconds <= 0) return
    const timer = setTimeout(() => setSeconds(seconds - 1), 1000)
    return () => clearTimeout(timer)
  }, [seconds])
  return [seconds, setSeconds] as const
}

interface WorkspaceProps {
  contestId: number
  problem: ProblemDetail
  /** The contest is over: code can still be written, but not run or submitted. */
  closed: boolean
}

/** Editor, runs and submissions of one problem. Mounted with `key={problem.id}`. */
export function Workspace({ contestId, problem, closed }: WorkspaceProps) {
  const { t } = useTranslation()
  const { toast, toastError, confirm } = useFeedback()
  const user = useUser()
  const client = useQueryClient()

  const [language, setLanguage] = useState<Language>(() => preferredLanguage(problem.languages))
  const draftKey: DraftKey = { userId: user.id, contestId, problemId: problem.id, language }
  const [code, setCode] = useState(() => loadDraft(draftKey) ?? LANGUAGES[language].starter)
  const [dirty, setDirty] = useState(false)

  const [input, setInput] = useState(problem.samples[0]?.input ?? '')
  const [panel, setPanel] = useState<Action>('run')
  const [menu, setMenu] = useState<HTMLElement | null>(null)
  const [started, setStarted] = useState<{ id: number; input: string } | null>(null)
  const [submissionId, setSubmissionId] = useState<number | null>(null)
  const [celebrated, setCelebrated] = useState<number | null>(null)
  const [runWait, setRunWait] = useCooldown()
  const [submitWait, setSubmitWait] = useCooldown()

  const run = useRun(started?.id ?? null)
  const submission = useSubmission(submissionId)

  const flush = useEvent(() => {
    if (!dirty) return
    // An untouched template isn't worth a draft.
    if (code === LANGUAGES[language].starter) clearDraft(draftKey)
    else saveDraft(draftKey, code)
    setDirty(false)
  })
  useEffect(() => {
    if (!dirty) return
    const timer = setTimeout(flush, AUTOSAVE_MS)
    return () => clearTimeout(timer)
  }, [code, dirty, flush])
  useEffect(() => {
    window.addEventListener('pagehide', flush)
    return () => {
      window.removeEventListener('pagehide', flush)
      flush()
    }
  }, [flush])

  const edit = (next: string) => {
    if (next === code) return
    // At once: Ctrl+Enter right after a keystroke must submit that keystroke too.
    flushSync(() => {
      setCode(next)
      setDirty(true)
    })
  }
  const switchLanguage = (next: Language) => {
    flush()
    savePreferredLanguage(next)
    setLanguage(next)
    setCode(loadDraft({ ...draftKey, language: next }) ?? LANGUAGES[next].starter)
    setDirty(false)
  }

  const runMutation = useMutation({
    mutationFn: () => runCode(contestId, problem.id, { language, source_code: code, input }),
    onSuccess: ({ run_id }) => setStarted({ id: run_id, input }),
    onError: (error) => {
      setRunWait(retrySeconds(error))
      toastError(error)
    },
  })
  const submitMutation = useMutation({
    mutationFn: () => submitCode(contestId, problem.id, { language, source_code: code }),
    onSuccess: ({ submission_id }) => {
      setSubmissionId(submission_id)
      void client.invalidateQueries({ queryKey: ['contest', contestId, 'submissions'] })
    },
    onError: (error) => {
      setSubmitWait(retrySeconds(error))
      toastError(error)
    },
  })

  const running =
    runMutation.isPending ||
    (started !== null &&
      !run.isError &&
      (!run.data || run.data.status === 'PENDING' || run.data.status === 'JUDGING'))
  const judging =
    submitMutation.isPending ||
    (submissionId !== null &&
      !submission.isError &&
      (!submission.data || isJudging(submission.data.status)))
  const canRun = !closed && !running && runWait === 0 && code.trim() !== ''
  const canSubmit = !closed && !judging && submitWait === 0 && code.trim() !== ''

  const start = useEvent((action: Action) => {
    if (action === 'run' ? !canRun : !canSubmit) return
    flush()
    setPanel(action)
    if (action === 'run') runMutation.mutate()
    else submitMutation.mutate()
  })

  // Ctrl+Enter and Ctrl+' also work while the focus is outside the editor.
  useEffect(() => {
    const onKey = (event: KeyboardEvent) => {
      if (!(event.ctrlKey || event.metaKey) || event.defaultPrevented) return
      if (event.key === 'Enter') start('submit')
      else if (event.key === "'") start('run')
      else return
      event.preventDefault()
    }
    window.addEventListener('keydown', onKey)
    return () => window.removeEventListener('keydown', onKey)
  }, [start])

  const replaceCode = async (title: string, action: string): Promise<boolean> =>
    code === LANGUAGES[language].starter ||
    confirm({ title, body: t('workspace.replaceBody'), action, danger: true })

  const loadLast = async () => {
    setMenu(null)
    try {
      const { items } = await listSubmissions(contestId, {
        page: 1,
        size: 1,
        problem_id: problem.id,
      })
      if (!items[0]) return toast(t('workspace.noSubmission'), 'info')
      const last = await getSubmission(items[0].id)
      if (last.source_code === code && last.language === language) {
        return toast(t('workspace.sameAsLast'), 'info')
      }
      if (!(await replaceCode(t('workspace.loadLastTitle'), t('workspace.loadLastAction')))) return
      if (last.language !== language) switchLanguage(last.language)
      setCode(last.source_code)
      setDirty(true)
    } catch (error) {
      toastError(error)
    }
  }
  const reset = async () => {
    setMenu(null)
    if (!(await replaceCode(t('workspace.resetTitle'), t('workspace.resetAction')))) return
    setCode(LANGUAGES[language].starter)
    setDirty(true)
  }

  const judged = submission.data
  const release = judged?.status === 'AC' && judged.id === submissionId && celebrated !== judged.id

  return (
    <Box
      sx={{
        display: 'flex',
        flexDirection: 'column',
        height: '100%',
        minHeight: 0,
        bgcolor: 'background.paper',
      }}
    >
      {release && (
        <BalloonRelease position={problem.position} onDone={() => setCelebrated(judged.id)} />
      )}
      <Stack
        direction="row"
        sx={{
          alignItems: 'center',
          gap: 1,
          px: 1.5,
          py: 1,
          borderBottom: '1px solid',
          borderColor: 'divider',
        }}
      >
        <Select
          value={language}
          onChange={(event) => switchLanguage(event.target.value as Language)}
          inputProps={{ 'aria-label': t('submission.language') }}
          sx={{ borderRadius: 99, minWidth: 118, typography: 'body2', fontWeight: 600 }}
        >
          {problem.languages.map((option) => (
            <MenuItem key={option} value={option}>
              {languageLabel(option)}
            </MenuItem>
          ))}
        </Select>
        <Typography
          variant="body2"
          color="text.secondary"
          noWrap
          sx={{ flex: 1, display: { xs: 'none', sm: 'block' } }}
        >
          {t(dirty ? 'workspace.saving' : 'workspace.saved')}
        </Typography>
        <Box sx={{ flex: 1, display: { sm: 'none' } }} />
        <Tooltip title={t('workspace.more')}>
          <IconButton
            size="small"
            aria-label={t('workspace.more')}
            onClick={(event) => setMenu(event.currentTarget)}
          >
            <MoreVertRounded />
          </IconButton>
        </Tooltip>
        <Menu anchorEl={menu} open={menu !== null} onClose={() => setMenu(null)}>
          <MenuItem onClick={() => void loadLast()}>
            <ListItemIcon>
              <HistoryRounded fontSize="small" />
            </ListItemIcon>
            {t('workspace.loadLast')}
          </MenuItem>
          <MenuItem onClick={() => void reset()}>
            <ListItemIcon>
              <RestartAltRounded fontSize="small" />
            </ListItemIcon>
            {t('workspace.reset')}
          </MenuItem>
        </Menu>
        <Tooltip title="Ctrl + '">
          <span>
            <Button
              variant="outlined"
              startIcon={<PlayArrowRounded />}
              disabled={!canRun}
              onClick={() => start('run')}
            >
              {runWait > 0 ? t('workspace.wait', { seconds: runWait }) : t('workspace.run')}
            </Button>
          </span>
        </Tooltip>
        <Tooltip title="Ctrl + Enter">
          <span>
            <Button variant="contained" disabled={!canSubmit} onClick={() => start('submit')}>
              {submitWait > 0
                ? t('workspace.wait', { seconds: submitWait })
                : t('workspace.submit')}
            </Button>
          </span>
        </Tooltip>
      </Stack>
      {closed && (
        <Alert severity="info" sx={{ borderRadius: 0 }}>
          {t('workspace.closed')}
        </Alert>
      )}

      <Box sx={{ flex: '3 1 0', minHeight: 220 }}>
        <CodeEditor
          value={code}
          onChange={edit}
          language={LANGUAGES[language].monaco}
          label={t('workspace.editor')}
          onSubmit={() => start('submit')}
          onRun={() => start('run')}
        />
      </Box>

      <Box
        sx={{
          flex: '2 1 0',
          minHeight: 210,
          display: 'flex',
          flexDirection: 'column',
          borderTop: '1px solid',
          borderColor: 'divider',
        }}
      >
        <Tabs
          value={panel}
          onChange={(_, value: Action) => setPanel(value)}
          sx={{ minHeight: 42, px: 1, '& .MuiTab-root': { minHeight: 42 } }}
        >
          <Tab
            value="run"
            label={t('workspace.tryTab')}
            id="tab-run"
            aria-controls="workspace-panel"
          />
          <Tab
            value="submit"
            label={t('workspace.resultTab')}
            id="tab-submit"
            aria-controls="workspace-panel"
          />
        </Tabs>
        <Box
          role="tabpanel"
          id="workspace-panel"
          aria-labelledby={`tab-${panel}`}
          sx={{ flex: 1, overflow: 'auto', p: 2 }}
        >
          {panel === 'run' ? (
            <RunPanel
              problem={problem}
              input={input}
              onInput={setInput}
              run={run.data}
              ranInput={started?.input ?? null}
              busy={running}
            />
          ) : submission.isError ? (
            <ErrorState error={submission.error} onRetry={() => void submission.refetch()} />
          ) : judged ? (
            <Stack spacing={2}>
              <SubmissionResult key={judged.id} submission={judged} />
              <Box>
                <Button component={Link} to={`/submissions/${judged.id}`} sx={{ ml: -1.5 }}>
                  {t('workspace.openSubmission')}
                </Button>
              </Box>
            </Stack>
          ) : judging ? (
            <JudgingStrip />
          ) : (
            <Typography variant="body2" color="text.secondary" sx={{ maxWidth: '56ch' }}>
              {t('workspace.noResult')}
            </Typography>
          )}
        </Box>
      </Box>
    </Box>
  )
}
