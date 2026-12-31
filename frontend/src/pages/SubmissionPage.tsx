import ReplayRounded from '@mui/icons-material/ReplayRounded'
import { Box, Button, Skeleton, Stack, Typography } from '@mui/material'
import { useMutation } from '@tanstack/react-query'
import { useTranslation } from 'react-i18next'
import { Link, useParams } from 'react-router-dom'

import { admin } from '../api/endpoints'
import { isJudging, useSubmission } from '../api/queries'
import { useUser } from '../auth/AuthContext'
import { CodeEditor } from '../components/CodeEditor'
import { CopyButton } from '../components/CodeBlock'
import { useFeedback } from '../components/feedback'
import { PageHeader, Sheet } from '../components/lists'
import { ErrorState } from '../components/states'
import { SubmissionResult } from '../components/SubmissionResult'
import { isNotFound } from '../lib/errors'
import { formatDateTime } from '../lib/format'
import { useTitle } from '../lib/hooks'
import { useLocalized } from '../lib/localized'
import { LANGUAGES, languageLabel } from '../lib/languages'
import { NotFoundPage } from './NotFoundPage'

const LINE_HEIGHT = 22

export function SubmissionPage() {
  const { t, i18n } = useTranslation()
  const { pick } = useLocalized()
  const id = Number(useParams().submissionId)
  const user = useUser()
  const { confirm, toast, toastError } = useFeedback()
  const query = useSubmission(id > 0 ? id : null)
  useTitle(id > 0 ? t('submission.title', { id }) : undefined)

  const rejudge = useMutation({
    mutationFn: () => admin.rejudgeSubmission(id),
    onSuccess: () => {
      toast(t('rejudge.started'), 'info')
      void query.refetch()
    },
    onError: toastError,
  })

  if (!(id > 0) || isNotFound(query.error)) return <NotFoundPage />
  if (query.isError) return <ErrorState error={query.error} onRetry={() => void query.refetch()} />
  if (query.isPending) return <Skeleton variant="rounded" height={320} />

  const submission = query.data
  const askRejudge = async () => {
    const yes = await confirm({
      title: t('rejudge.oneTitle'),
      body: t('rejudge.oneBody'),
      action: t('rejudge.action'),
    })
    if (yes) rejudge.mutate()
  }
  const lines = submission.source_code.split('\n').length

  return (
    <>
      <PageHeader
        title={pick(submission.problem_title, submission.problem_title_vi)}
        description={
          <>
            {submission.username !== user.username && (
              <>
                <strong>{submission.full_name}</strong> ({submission.username}),{' '}
              </>
            )}
            {t('submission.meta', {
              id: submission.id,
              language: languageLabel(submission.language),
              time: formatDateTime(submission.created_at, i18n.language),
            })}
          </>
        }
        actions={
          <>
            {user.role === 'admin' && (
              <Button
                variant="outlined"
                startIcon={<ReplayRounded />}
                disabled={isJudging(submission.status) || rejudge.isPending}
                onClick={() => void askRejudge()}
              >
                {t('rejudge.action')}
              </Button>
            )}
            <Button
              component={Link}
              to={`/contests/${submission.contest_id}/problems/${submission.problem_id}`}
              variant="contained"
            >
              {t('submission.openProblem')}
            </Button>
          </>
        }
      />
      <Stack spacing={3}>
        <Sheet>
          <SubmissionResult submission={submission} />
        </Sheet>
        <Sheet flush>
          <Stack
            direction="row"
            sx={{ justifyContent: 'space-between', alignItems: 'center', pl: 3, pr: 1.5, py: 1 }}
          >
            <Typography variant="h3" component="h2">
              {t('submission.sourceCode')}
            </Typography>
            <CopyButton text={submission.source_code} label={t('submission.copyCode')} />
          </Stack>
          <Box sx={{ borderTop: '1px solid', borderColor: 'divider' }}>
            <CodeEditor
              readOnly
              height={Math.min(640, Math.max(6, lines + 1) * LINE_HEIGHT + 24)}
              value={submission.source_code}
              language={LANGUAGES[submission.language].monaco}
              label={t('submission.sourceCode')}
            />
          </Box>
        </Sheet>
      </Stack>
    </>
  )
}
