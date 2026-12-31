import AddRounded from '@mui/icons-material/AddRounded'
import {
  Box,
  Button,
  Stack,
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
import { Link } from 'react-router-dom'

import { admin } from '../../api/endpoints'
import { LevelBadge, SolvedMark, Tag } from '../../components/badges'
import { PageHeader, Pager, SearchBox, Sheet } from '../../components/lists'
import { EmptyState, ErrorState, ListSkeleton } from '../../components/states'
import { useListParams, useTitle } from '../../lib/hooks'
import { useLocalized } from '../../lib/localized'

export function AdminProblemsPage() {
  const { t } = useTranslation()
  const { pick, tagName } = useLocalized()
  const { search, page, size, update, setPage, setSize } = useListParams(25)
  const query = useQuery({
    queryKey: ['admin', 'problems', { page, size, search }],
    queryFn: ({ signal }) => admin.listProblems({ page, size, search }, signal),
    placeholderData: keepPreviousData,
  })
  useTitle(t('nav.adminProblems'))
  return (
    <>
      <PageHeader
        accent="teal"
        title={t('nav.adminProblems')}
        actions={
          <Button
            component={Link}
            to="/admin/problems/new"
            variant="contained"
            startIcon={<AddRounded />}
          >
            {t('admin.newProblem')}
          </Button>
        }
      />
      <Box sx={{ mb: 2 }}>
        <SearchBox
          value={search}
          onChange={(value) => update({ search: value })}
          label={t('problems.search')}
        />
      </Box>
      {query.isPending && <ListSkeleton />}
      {query.isError && <ErrorState error={query.error} onRetry={() => void query.refetch()} />}
      {query.data?.total === 0 && (
        <EmptyState title={search ? t('problems.noMatch', { search }) : t('admin.noProblems')}>
          {t(search ? 'problems.noMatchBody' : 'admin.noProblemsBody')}
        </EmptyState>
      )}
      {query.data && query.data.total > 0 && (
        <>
          <Sheet flush>
            <TableContainer>
              <Table>
                <TableHead>
                  <TableRow>
                    <TableCell>{t('problems.problem')}</TableCell>
                    <TableCell>{t('problems.level')}</TableCell>
                    <TableCell>{t('admin.tags')}</TableCell>
                    <TableCell align="right">{t('admin.tests')}</TableCell>
                    <TableCell align="right">{t('nav.contests')}</TableCell>
                    <TableCell>{t('nav.practice')}</TableCell>
                  </TableRow>
                </TableHead>
                <TableBody>
                  {query.data.items.map((problem) => (
                    <TableRow
                      key={problem.id}
                      hover
                      sx={{ position: 'relative', '&:last-child td': { border: 0 } }}
                    >
                      <TableCell>
                        <Typography
                          component={Link}
                          to={`/admin/problems/${problem.id}`}
                          sx={{
                            fontWeight: 600,
                            color: 'text.primary',
                            textDecoration: 'none',
                            '&::after': { content: '""', position: 'absolute', inset: 0 },
                          }}
                        >
                          {pick(problem.title, problem.title_vi)}
                        </Typography>
                        <Typography variant="body2" color="text.secondary">
                          {problem.code}
                        </Typography>
                      </TableCell>
                      <TableCell>
                        <LevelBadge level={problem.level} />
                      </TableCell>
                      <TableCell>
                        <Stack direction="row" sx={{ gap: 0.5, flexWrap: 'wrap' }}>
                          {problem.tags.map((tag) => (
                            <Tag key={tag} name={tag}>
                              {tagName(tag)}
                            </Tag>
                          ))}
                        </Stack>
                      </TableCell>
                      <TableCell
                        align="right"
                        className="tabular"
                        sx={{ color: problem.testcase_count ? undefined : 'error.main' }}
                      >
                        {problem.testcase_count || t('admin.noTests')}
                      </TableCell>
                      <TableCell align="right" className="tabular">
                        {problem.contest_count}
                      </TableCell>
                      <TableCell>{problem.is_practice && <SolvedMark />}</TableCell>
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
