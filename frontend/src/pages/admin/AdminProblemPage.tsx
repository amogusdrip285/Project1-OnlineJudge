import UploadFileRounded from '@mui/icons-material/UploadFileRounded'
import { Alert, Box, Stack, TextField, Typography } from '@mui/material'
import { useMutation, useQuery, useQueryClient } from '@tanstack/react-query'
import { useState } from 'react'
import { useTranslation } from 'react-i18next'
import { useParams } from 'react-router-dom'

import { admin } from '../../api/endpoints'
import type { AdminProblem } from '../../api/types'
import { useFeedback } from '../../components/feedback'
import { FilePicker } from '../../components/FilePicker'
import { PageHeader, Sheet } from '../../components/lists'
import { ErrorState, ListSkeleton } from '../../components/states'
import { errorText, isNotFound } from '../../lib/errors'
import { useTitle } from '../../lib/hooks'
import { NotFoundPage } from '../NotFoundPage'
import { ProblemForm } from './ProblemForm'

function Testcases({ problem }: { problem: AdminProblem }) {
  const { t } = useTranslation()
  const { confirm, toast } = useFeedback()
  const client = useQueryClient()
  const [samples, setSamples] = useState('1')
  // The only endpoint with the number of tests is the list; the code is unique.
  const key = ['admin', 'problems', { page: 1, size: 100, search: problem.code }]
  const list = useQuery({
    queryKey: key,
    queryFn: ({ signal }) =>
      admin.listProblems({ page: 1, size: 100, search: problem.code }, signal),
  })
  const count = list.data?.items.find((item) => item.id === problem.id)?.testcase_count
  const upload = useMutation({
    mutationFn: (file: File) => admin.uploadTestcases(problem.id, file, Number(samples) || 0),
    onSuccess: ({ testcase_count }) => {
      toast(t('testcases.uploaded', { count: testcase_count }))
      void client.invalidateQueries({ queryKey: ['admin'] })
    },
  })
  const pick = async (file: File) => {
    const yes =
      !count ||
      (await confirm({
        title: t('testcases.replaceTitle', { count }),
        body: t('testcases.replaceBody'),
        action: t('testcases.replaceAction'),
        danger: true,
      }))
    if (yes) upload.mutate(file)
  }
  return (
    <Sheet>
      <Typography variant="h2">{t('testcases.title')}</Typography>
      <Typography sx={{ mt: 1 }}>
        {count === undefined
          ? ' '
          : count > 0
            ? t('testcases.count', { count })
            : t('testcases.none')}
      </Typography>
      <Typography color="text.secondary" sx={{ my: 1.5, maxWidth: '65ch' }}>
        {t('testcases.format')}
      </Typography>
      <Stack direction="row" sx={{ gap: 2, alignItems: 'center', flexWrap: 'wrap' }}>
        <TextField
          type="number"
          label={t('testcases.samples')}
          value={samples}
          onChange={(event) => setSamples(event.target.value)}
          sx={{ width: 200 }}
          slotProps={{ htmlInput: { min: 0, max: 500 } }}
        />
        <FilePicker
          accept=".zip,application/zip"
          onPick={(file) => void pick(file)}
          loading={upload.isPending}
          icon={<UploadFileRounded />}
        >
          {t('testcases.choose')}
        </FilePicker>
      </Stack>
      {upload.isError && (
        <Alert severity="error" sx={{ mt: 2 }}>
          {errorText(upload.error)}
        </Alert>
      )}
    </Sheet>
  )
}

function Checker({ problem }: { problem: AdminProblem }) {
  const { t } = useTranslation()
  const { toast } = useFeedback()
  const client = useQueryClient()
  const upload = useMutation({
    // Uploading a checker means using it.
    mutationFn: async (file: File) => {
      await admin.uploadChecker(problem.id, file)
      return admin.updateProblem(problem.id, { checker_type: 'custom' })
    },
    onSuccess: (saved) => {
      client.setQueryData(['admin', 'problem', problem.id], saved)
      toast(t('checker.uploaded'))
    },
  })
  return (
    <Sheet>
      <Typography variant="h2">{t('checker.custom')}</Typography>
      <Typography color="text.secondary" sx={{ my: 1.5, maxWidth: '65ch' }}>
        {t('checker.format')}
      </Typography>
      <FilePicker
        accept=".cpp,.cc,text/x-c++src"
        onPick={(file) => upload.mutate(file)}
        loading={upload.isPending}
        icon={<UploadFileRounded />}
      >
        {t(problem.checker_type === 'custom' ? 'checker.replace' : 'checker.choose')}
      </FilePicker>
      {upload.isError && (
        <Alert severity="error" sx={{ mt: 2 }}>
          {errorText(upload.error)}
        </Alert>
      )}
    </Sheet>
  )
}

export function NewProblemPage() {
  const { t } = useTranslation()
  useTitle(t('admin.newProblem'))
  return (
    <>
      <PageHeader title={t('admin.newProblem')} description={t('admin.newProblemLead')} />
      <Sheet>
        <ProblemForm />
      </Sheet>
    </>
  )
}

export function AdminProblemPage() {
  const id = Number(useParams().problemId)
  const query = useQuery({
    queryKey: ['admin', 'problem', id],
    queryFn: ({ signal }) => admin.getProblem(id, signal),
    enabled: id > 0,
  })
  const problem = query.data
  useTitle(problem?.title)
  if (!(id > 0) || isNotFound(query.error)) return <NotFoundPage />
  if (query.isError) return <ErrorState error={query.error} onRetry={() => void query.refetch()} />
  if (!problem) return <ListSkeleton />
  return (
    <>
      <PageHeader title={problem.title} description={problem.code} />
      <Stack spacing={3}>
        <Testcases problem={problem} />
        <Sheet>
          <Box>
            {/* A new checker type set by the upload below must show up in the form. */}
            <ProblemForm key={`${problem.id}-${problem.checker_type}`} problem={problem} />
          </Box>
        </Sheet>
        <Checker problem={problem} />
      </Stack>
    </>
  )
}
