import { useQuery } from '@tanstack/react-query'
import { useTranslation } from 'react-i18next'

import { submissionsQuery } from '../../api/queries'
import { Pager, Sheet } from '../../components/lists'
import { EmptyState, ErrorState, ListSkeleton } from '../../components/states'
import { SubmissionsTable } from '../../components/SubmissionsTable'
import { useListParams } from '../../lib/hooks'

export function SubmissionsTab({ contestId }: { contestId: number }) {
  const { t } = useTranslation()
  const { page, size, setPage, setSize } = useListParams(10)
  const query = useQuery(submissionsQuery(contestId, { page, size }))
  if (query.isPending) return <ListSkeleton />
  if (query.isError) return <ErrorState error={query.error} onRetry={() => void query.refetch()} />
  if (query.data.total === 0) {
    return <EmptyState title={t('submissions.empty')}>{t('submissions.emptyBody')}</EmptyState>
  }
  return (
    <>
      <Sheet flush>
        <SubmissionsTable items={query.data.items} />
      </Sheet>
      <Pager page={page} size={size} total={query.data.total} onPage={setPage} onSize={setSize} />
    </>
  )
}
