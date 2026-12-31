import {
  Box,
  Table,
  TableBody,
  TableCell,
  TableContainer,
  TableHead,
  TableRow,
  Typography,
} from '@mui/material'
import { keepPreviousData, useQuery } from '@tanstack/react-query'
import { useTranslation } from 'react-i18next'

import { admin } from '../../api/endpoints'
import { PageHeader, Pager, SearchBox, Sheet } from '../../components/lists'
import { EmptyState, ErrorState, ListSkeleton } from '../../components/states'
import { formatDateTime } from '../../lib/format'
import { useListParams, useTitle } from '../../lib/hooks'
import { ImportUsers } from './ImportUsers'

export function AdminUsersPage() {
  const { t, i18n } = useTranslation()
  const { search, page, size, update, setPage, setSize } = useListParams(25)
  const query = useQuery({
    queryKey: ['admin', 'users', { page, size, search }],
    queryFn: ({ signal }) => admin.listUsers({ page, size, search }, signal),
    placeholderData: keepPreviousData,
  })
  useTitle(t('nav.adminUsers'))
  return (
    <>
      <PageHeader accent="pink" title={t('nav.adminUsers')} />
      <Sheet>
        <Typography variant="h2" sx={{ mb: 1 }}>
          {t('import.title')}
        </Typography>
        <ImportUsers />
      </Sheet>
      <Box sx={{ mt: 4, mb: 2 }}>
        <SearchBox
          value={search}
          onChange={(value) => update({ search: value })}
          label={t('admin.searchStudent')}
        />
      </Box>
      {query.isPending && <ListSkeleton />}
      {query.isError && <ErrorState error={query.error} onRetry={() => void query.refetch()} />}
      {query.data?.total === 0 && <EmptyState title={t('participants.noUser')} />}
      {query.data && query.data.total > 0 && (
        <>
          <Sheet flush>
            <TableContainer>
              <Table>
                <TableHead>
                  <TableRow>
                    <TableCell>{t('admin.fullName')}</TableCell>
                    <TableCell>{t('login.username')}</TableCell>
                    <TableCell>{t('register.email')}</TableCell>
                    <TableCell>{t('admin.role')}</TableCell>
                    <TableCell>{t('admin.createdAt')}</TableCell>
                  </TableRow>
                </TableHead>
                <TableBody>
                  {query.data.items.map((user) => (
                    <TableRow key={user.id} sx={{ '&:last-child td': { border: 0 } }}>
                      <TableCell sx={{ fontWeight: 600 }}>{user.full_name}</TableCell>
                      <TableCell>{user.username}</TableCell>
                      <TableCell>{user.email}</TableCell>
                      <TableCell>{t(`role.${user.role}`)}</TableCell>
                      <TableCell sx={{ whiteSpace: 'nowrap' }}>
                        {formatDateTime(user.created_at, i18n.language)}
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
