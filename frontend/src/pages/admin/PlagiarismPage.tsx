import { Alert, Box, Button, ButtonBase, Skeleton, Stack, Typography } from '@mui/material'
import { useQuery } from '@tanstack/react-query'
import { useState } from 'react'
import { useTranslation } from 'react-i18next'
import { Link, useLocation, useParams } from 'react-router-dom'

import { admin, getSubmission } from '../../api/endpoints'
import type { PlagiarismReport } from '../../api/types'
import { CodeEditor } from '../../components/CodeEditor'
import { PageHeader, Sheet } from '../../components/lists'
import { EmptyState, ErrorState } from '../../components/states'
import { JudgingStrip } from '../../components/TestStrip'
import { isNotFound } from '../../lib/errors'
import { useTitle } from '../../lib/hooks'
import { LANGUAGES } from '../../lib/languages'
import { NotFoundPage } from '../NotFoundPage'

type Pair = PlagiarismReport['pairs'][number]
const POLL_MS = 1500

function Source({ id, username }: { id: number; username: string }) {
  const { t } = useTranslation()
  const { data, error } = useQuery({
    queryKey: ['submission', id],
    queryFn: ({ signal }) => getSubmission(id, signal),
  })
  return (
    <Box sx={{ minWidth: 0 }}>
      <Stack
        direction="row"
        sx={{ justifyContent: 'space-between', alignItems: 'center', px: 2, py: 1 }}
      >
        <Typography sx={{ fontWeight: 600 }}>{data?.full_name ?? username}</Typography>
        <Button component={Link} to={`/submissions/${id}`} size="small">
          {t('plagiarism.openSubmission', { id })}
        </Button>
      </Stack>
      {error ? (
        <ErrorState error={error} />
      ) : data ? (
        <CodeEditor
          readOnly
          height={460}
          value={data.source_code}
          language={LANGUAGES[data.language].monaco}
          label={t('plagiarism.codeOf', { name: data.full_name })}
        />
      ) : (
        <Skeleton variant="rectangular" height={460} />
      )}
    </Box>
  )
}

export function PlagiarismPage() {
  const { t } = useTranslation()
  const id = Number(useParams().jobId)
  const state = useLocation().state as { title?: string; contestId?: number } | null
  const [selected, setSelected] = useState<Pair | null>(null)
  const query = useQuery({
    queryKey: ['admin', 'plagiarism', id],
    queryFn: ({ signal }) => admin.getPlagiarism(id, signal),
    enabled: id > 0,
    refetchInterval: ({ state: { data } }) =>
      data?.status === 'PENDING' || data?.status === 'RUNNING' ? POLL_MS : false,
  })
  useTitle(t('plagiarism.title'))
  if (!(id > 0) || isNotFound(query.error)) return <NotFoundPage />
  if (query.isError) return <ErrorState error={query.error} onRetry={() => void query.refetch()} />
  const report = query.data
  const pair = selected ?? report?.pairs[0]

  return (
    <>
      <PageHeader
        title={t('plagiarism.title')}
        description={
          <>
            {state?.title && <strong>{state.title}. </strong>}
            {t('plagiarism.lead')}
          </>
        }
        actions={
          state?.contestId && (
            <Button
              component={Link}
              to={`/admin/contests/${state.contestId}?tab=problems`}
              variant="outlined"
            >
              {t('problem.backToContest')}
            </Button>
          )
        }
      />
      {(!report || report.status === 'PENDING' || report.status === 'RUNNING') && (
        <Stack spacing={1.5} role="status">
          <Typography>{t('plagiarism.running')}</Typography>
          <JudgingStrip />
        </Stack>
      )}
      {report?.status === 'FAILED' && <Alert severity="error">{t('plagiarism.failed')}</Alert>}
      {report?.status === 'DONE' && report.pairs.length === 0 && (
        <EmptyState title={t('plagiarism.none')}>{t('plagiarism.noneBody')}</EmptyState>
      )}
      {report?.status === 'DONE' && pair && (
        <Stack spacing={3}>
          <Sheet flush>
            <Box
              component="ul"
              sx={{ listStyle: 'none', m: 0, p: 0, maxHeight: 340, overflow: 'auto' }}
            >
              {report.pairs.map((item) => {
                const percent = Math.round(item.similarity * 100)
                const active = item === pair
                return (
                  <Box
                    component="li"
                    key={`${item.a.submission_id}-${item.b.submission_id}`}
                    sx={{ '& + &': { borderTop: '1px solid', borderColor: 'divider' } }}
                  >
                    <ButtonBase
                      onClick={() => setSelected(item)}
                      aria-pressed={active}
                      sx={{
                        width: '100%',
                        display: 'grid',
                        gridTemplateColumns: {
                          xs: '1fr 70px',
                          sm: 'minmax(0, 1fr) minmax(0, 1fr) 56px',
                        },
                        gap: 2,
                        px: 3,
                        py: 1.5,
                        textAlign: 'left',
                        bgcolor: active ? 'primary.light' : 'transparent',
                      }}
                    >
                      <Typography variant="body2" sx={{ fontWeight: 600 }}>
                        {t('plagiarism.pair', { a: item.a.username, b: item.b.username })}
                      </Typography>
                      <Box
                        aria-hidden="true"
                        sx={{
                          display: { xs: 'none', sm: 'block' },
                          height: 10,
                          borderRadius: 1,
                          bgcolor: 'divider',
                        }}
                      >
                        <Box
                          sx={{
                            width: `${percent}%`,
                            height: '100%',
                            borderRadius: 1,
                            bgcolor: 'primary.main',
                          }}
                        />
                      </Box>
                      <Typography variant="body2" className="tabular" sx={{ textAlign: 'right' }}>
                        {percent}%
                      </Typography>
                    </ButtonBase>
                  </Box>
                )
              })}
            </Box>
          </Sheet>
          <Sheet flush>
            <Box
              sx={{
                display: 'grid',
                gridTemplateColumns: { md: '1fr 1fr' },
                '& > div + div': {
                  borderLeft: { md: '1px solid' },
                  borderColor: { md: 'divider' },
                },
              }}
            >
              <Source
                key={`a${pair.a.submission_id}`}
                id={pair.a.submission_id}
                username={pair.a.username}
              />
              <Source
                key={`b${pair.b.submission_id}`}
                id={pair.b.submission_id}
                username={pair.b.username}
              />
            </Box>
          </Sheet>
        </Stack>
      )}
    </>
  )
}
