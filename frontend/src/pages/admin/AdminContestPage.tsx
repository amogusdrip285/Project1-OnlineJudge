import DownloadRounded from '@mui/icons-material/DownloadRounded'
import { Box, Button, Tab, Tabs } from '@mui/material'
import { useMutation, useQuery } from '@tanstack/react-query'
import { useTranslation } from 'react-i18next'
import { Link, useParams, useSearchParams } from 'react-router-dom'

import { admin } from '../../api/endpoints'
import { useFeedback } from '../../components/feedback'
import { PageHeader, Sheet } from '../../components/lists'
import { ErrorState, ListSkeleton } from '../../components/states'
import { downloadBlob } from '../../lib/download'
import { isNotFound } from '../../lib/errors'
import { useTitle } from '../../lib/hooks'
import { NotFoundPage } from '../NotFoundPage'
import { AdminAnnouncements } from './AdminAnnouncements'
import { ContestForm } from './ContestForm'
import { ContestProblems } from './ContestProblems'
import { ContestSubmissions } from './ContestSubmissions'
import { Participants } from './Participants'

const TABS = ['settings', 'problems', 'submissions', 'participants', 'announcements'] as const

export function NewContestPage() {
  const { t } = useTranslation()
  useTitle(t('admin.newContest'))
  return (
    <>
      <PageHeader title={t('admin.newContest')} />
      <Sheet>
        <ContestForm />
      </Sheet>
    </>
  )
}

export function AdminContestPage() {
  const { t } = useTranslation()
  const id = Number(useParams().contestId)
  const [params, setParams] = useSearchParams()
  const { toastError } = useFeedback()
  const query = useQuery({
    queryKey: ['admin', 'contest', id],
    queryFn: ({ signal }) => admin.getContest(id, signal),
    enabled: id > 0,
  })
  const contest = query.data
  useTitle(contest?.title)
  const exportScores = useMutation({
    mutationFn: () => admin.exportScores(id),
    onSuccess: (blob) => downloadBlob(blob, `${contest?.code ?? id}_scores.csv`),
    onError: toastError,
  })

  if (!(id > 0) || isNotFound(query.error)) return <NotFoundPage />
  if (query.isError) return <ErrorState error={query.error} onRetry={() => void query.refetch()} />
  if (!contest) return <ListSkeleton />
  const tab = TABS.find((name) => name === params.get('tab')) ?? 'settings'

  return (
    <>
      <PageHeader
        title={contest.title}
        description={contest.code}
        actions={
          <>
            <Button
              variant="outlined"
              startIcon={<DownloadRounded />}
              loading={exportScores.isPending}
              onClick={() => exportScores.mutate()}
            >
              {t('admin.exportScores')}
            </Button>
            <Button component={Link} to={`/contests/${id}`} variant="outlined">
              {t('admin.viewContest')}
            </Button>
          </>
        }
      />
      <Tabs
        value={tab}
        onChange={(_, value: string) => setParams({ tab: value })}
        variant="scrollable"
        allowScrollButtonsMobile
        sx={{ mb: 3, borderBottom: '1px solid', borderColor: 'divider' }}
      >
        {TABS.map((name) => (
          <Tab
            key={name}
            value={name}
            label={t(`tabs.${name}`)}
            id={`tab-${name}`}
            aria-controls="admin-panel"
          />
        ))}
      </Tabs>
      <Box role="tabpanel" id="admin-panel" aria-labelledby={`tab-${tab}`}>
        {tab === 'settings' && (
          <Sheet>
            <ContestForm key={contest.id} contest={contest} />
          </Sheet>
        )}
        {tab === 'problems' && <ContestProblems contestId={id} />}
        {tab === 'submissions' && <ContestSubmissions contestId={id} />}
        {tab === 'participants' && <Participants contestId={id} isPublic={contest.is_public} />}
        {tab === 'announcements' && <AdminAnnouncements contestId={id} />}
      </Box>
    </>
  )
}
