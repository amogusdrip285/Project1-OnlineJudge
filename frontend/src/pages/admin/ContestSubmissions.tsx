import { MenuItem, Select, Stack } from '@mui/material'
import { keepPreviousData, useQuery } from '@tanstack/react-query'
import { useTranslation } from 'react-i18next'

import { admin } from '../../api/endpoints'
import { Pager, SearchBox, Sheet } from '../../components/lists'
import { EmptyState, ErrorState, ListSkeleton } from '../../components/states'
import { SubmissionsTable } from '../../components/SubmissionsTable'
import { useListParams } from '../../lib/hooks'
import { useLocalized } from '../../lib/localized'

const STATUSES = ['AC', 'PARTIAL', 'WA', 'TLE', 'MLE', 'RE', 'CE', 'SE', 'PENDING', 'JUDGING']
const REFRESH_MS = 5000

export function ContestSubmissions({ contestId }: { contestId: number }) {
  const { t } = useTranslation()
  const { pick } = useLocalized()
  const { params, search, page, size, update, setPage, setSize } = useListParams(25)
  const status = params.get('status') ?? ''
  const problem = params.get('problem') ?? ''
  const problems = useQuery({
    queryKey: ['admin', 'contest', contestId, 'problems'],
    queryFn: ({ signal }) => admin.listContestProblems(contestId, signal),
  })
  const filters = { page, size, search, status, problem_id: Number(problem) || undefined }
  const query = useQuery({
    queryKey: ['admin', 'contest', contestId, 'submissions', filters],
    queryFn: ({ signal }) => admin.listContestSubmissions(contestId, filters, signal),
    placeholderData: keepPreviousData,
    refetchInterval: REFRESH_MS,
  })
  const select = { borderRadius: 99, bgcolor: 'background.paper', minWidth: 160, maxWidth: 280 }
  return (
    <>
      <Stack direction="row" sx={{ gap: 1.5, flexWrap: 'wrap', mb: 2 }}>
        <SearchBox
          value={search}
          onChange={(value) => update({ search: value })}
          label={t('admin.searchStudent')}
        />
        <Select
          value={problem}
          displayEmpty
          onChange={(event) => update({ problem: event.target.value })}
          inputProps={{ 'aria-label': t('problems.problem') }}
          sx={select}
        >
          <MenuItem value="">{t('admin.anyProblem')}</MenuItem>
          {problems.data?.map((item) => (
            <MenuItem key={item.problem_id} value={String(item.problem_id)}>
              {pick(item.title, item.title_vi)}
            </MenuItem>
          ))}
        </Select>
        <Select
          value={status}
          displayEmpty
          onChange={(event) => update({ status: event.target.value })}
          inputProps={{ 'aria-label': t('submission.result') }}
          sx={select}
        >
          <MenuItem value="">{t('admin.anyResult')}</MenuItem>
          {STATUSES.map((option) => (
            <MenuItem key={option} value={option}>
              {t(`status.${option}`)}
            </MenuItem>
          ))}
        </Select>
      </Stack>
      {query.isPending && <ListSkeleton />}
      {query.isError && <ErrorState error={query.error} onRetry={() => void query.refetch()} />}
      {query.data?.total === 0 && <EmptyState title={t('admin.noSubmissions')} />}
      {query.data && query.data.total > 0 && (
        <>
          <Sheet flush>
            <SubmissionsTable items={query.data.items} showUser />
          </Sheet>
          <Pager
            page={page}
            size={size}
            total={query.data.total}
            onPage={setPage}
            onSize={setSize}
          />
        </>
      )}
    </>
  )
}
