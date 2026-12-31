import AddRounded from '@mui/icons-material/AddRounded'
import {
  Button,
  Table,
  TableBody,
  TableCell,
  TableContainer,
  TableHead,
  TableRow,
  Typography,
} from '@mui/material'
import { useQuery } from '@tanstack/react-query'
import { useTranslation } from 'react-i18next'
import { Link } from 'react-router-dom'

import { contestsQuery } from '../../api/queries'
import { ContestStatusBadge } from '../../components/badges'
import { PageHeader, Pager, Sheet } from '../../components/lists'
import { EmptyState, ErrorState, ListSkeleton } from '../../components/states'
import { formatDateTime } from '../../lib/format'
import { useListParams, useTitle } from '../../lib/hooks'

export function AdminContestsPage() {
  const { t, i18n } = useTranslation()
  const { page, size, setPage, setSize } = useListParams(25)
  const query = useQuery(contestsQuery({ page, size }))
  useTitle(t('nav.adminContests'))
  return (
    <>
      <PageHeader
        accent="orange"
        title={t('nav.adminContests')}
        actions={
          <Button
            component={Link}
            to="/admin/contests/new"
            variant="contained"
            startIcon={<AddRounded />}
          >
            {t('admin.newContest')}
          </Button>
        }
      />
      {query.isPending && <ListSkeleton />}
      {query.isError && <ErrorState error={query.error} onRetry={() => void query.refetch()} />}
      {query.data?.total === 0 && (
        <EmptyState title={t('admin.noContests')}>{t('admin.noContestsBody')}</EmptyState>
      )}
      {query.data && query.data.total > 0 && (
        <>
          <Sheet flush>
            <TableContainer>
              <Table>
                <TableHead>
                  <TableRow>
                    <TableCell>{t('admin.contest')}</TableCell>
                    <TableCell>{t('admin.status')}</TableCell>
                    <TableCell align="right">{t('nav.adminProblems')}</TableCell>
                    <TableCell>{t('admin.starts')}</TableCell>
                    <TableCell>{t('admin.ends')}</TableCell>
                  </TableRow>
                </TableHead>
                <TableBody>
                  {query.data.items.map((contest) => (
                    <TableRow key={contest.id} hover sx={{ position: 'relative' }}>
                      <TableCell>
                        <Typography
                          component={Link}
                          to={`/admin/contests/${contest.id}`}
                          sx={{
                            fontWeight: 600,
                            color: 'text.primary',
                            textDecoration: 'none',
                            '&::after': { content: '""', position: 'absolute', inset: 0 },
                          }}
                        >
                          {contest.title}
                        </Typography>
                        <Typography variant="body2" color="text.secondary">
                          {contest.code}
                        </Typography>
                      </TableCell>
                      <TableCell>
                        <ContestStatusBadge status={contest.status} />
                      </TableCell>
                      <TableCell align="right" className="tabular">
                        {contest.problem_count}
                      </TableCell>
                      <TableCell sx={{ whiteSpace: 'nowrap' }}>
                        {formatDateTime(contest.start_time, i18n.language)}
                      </TableCell>
                      <TableCell sx={{ whiteSpace: 'nowrap' }}>
                        {formatDateTime(contest.end_time, i18n.language)}
                      </TableCell>
                    </TableRow>
                  ))}
                </TableBody>
              </Table>
            </TableContainer>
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
