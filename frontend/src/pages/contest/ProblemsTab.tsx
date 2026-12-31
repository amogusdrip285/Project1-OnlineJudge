import {
  Box,
  Table,
  TableBody,
  TableCell,
  TableContainer,
  TableHead,
  TableRow,
  TableSortLabel,
  Typography,
} from '@mui/material'
import { useQuery, useQueryClient } from '@tanstack/react-query'
import { useState } from 'react'
import { useTranslation } from 'react-i18next'
import { Link } from 'react-router-dom'

import { problemQuery, problemsQuery } from '../../api/queries'
import { Balloon } from '../../components/Balloon'
import { LevelBadge, SolvedMark } from '../../components/badges'
import { Pager, SearchBox, Sheet } from '../../components/lists'
import { EmptyState, ErrorState, ListSkeleton } from '../../components/states'
import { useLocalized } from '../../lib/localized'
import { useListParams } from '../../lib/hooks'

type SolvedSort = 'asc' | 'desc' | null
const NEXT_SORT = { null: 'desc', desc: 'asc', asc: null } as const

export function ProblemsTab({ contestId }: { contestId: number }) {
  const { t } = useTranslation()
  const { pick } = useLocalized()
  const client = useQueryClient()
  const { search, page, size, update, setPage, setSize } = useListParams(10)
  const [sort, setSort] = useState<SolvedSort>(null)
  const query = useQuery(problemsQuery(contestId, { page, size, search }))

  if (query.isError) return <ErrorState error={query.error} onRetry={() => void query.refetch()} />
  const rate = (item: { solved_count: number; attempted_count: number }) =>
    item.attempted_count ? item.solved_count / item.attempted_count : -1
  const items = [...(query.data?.items ?? [])]
  if (sort) items.sort((a, b) => (sort === 'asc' ? rate(a) - rate(b) : rate(b) - rate(a)))

  return (
    <>
      <Box sx={{ mb: 2 }}>
        <SearchBox
          value={search}
          onChange={(value) => update({ search: value })}
          label={t('problems.search')}
        />
      </Box>
      {query.isPending && <ListSkeleton />}
      {query.data?.total === 0 && (
        <EmptyState title={search ? t('problems.noMatch', { search }) : t('problems.empty')}>
          {search ? t('problems.noMatchBody') : t('problems.emptyBody')}
        </EmptyState>
      )}
      {query.data && query.data.total > 0 && (
        <>
          <Sheet flush>
            <TableContainer
              sx={{ opacity: query.isPlaceholderData ? 0.6 : 1, transition: 'opacity .15s' }}
            >
              <Table>
                <TableHead>
                  <TableRow>
                    <TableCell>{t('problems.problem')}</TableCell>
                    <TableCell sx={{ display: { xs: 'none', md: 'table-cell' } }}>
                      {t('problems.level')}
                    </TableCell>
                    <TableCell
                      align="right"
                      sx={{ display: { xs: 'none', sm: 'table-cell' } }}
                      sortDirection={sort ?? false}
                    >
                      <TableSortLabel
                        active={sort !== null}
                        direction={sort ?? 'desc'}
                        onClick={() => setSort(NEXT_SORT[`${sort}`])}
                      >
                        {t('problems.solvedAttempted')}
                      </TableSortLabel>
                    </TableCell>
                    <TableCell align="right">{t('problems.points')}</TableCell>
                    <TableCell sx={{ width: { xs: 40, sm: 56 }, px: { xs: 0.5, sm: 2 } }}>
                      <span className="visually-hidden">{t('problems.complete')}</span>
                    </TableCell>
                  </TableRow>
                </TableHead>
                <TableBody>
                  {items.map((problem) => (
                    <TableRow
                      key={problem.id}
                      hover
                      onMouseEnter={() =>
                        void client.prefetchQuery({
                          ...problemQuery(contestId, problem.id),
                          staleTime: 10_000,
                        })
                      }
                      sx={{ position: 'relative', '&:last-child td': { border: 0 } }}
                    >
                      <TableCell>
                        <Box sx={{ display: 'flex', alignItems: 'center', gap: 2 }}>
                          <Balloon
                            position={problem.position}
                            level={problem.points_earned / problem.max_points}
                            size={30}
                          />
                          <Box sx={{ minWidth: 0 }}>
                            <Typography
                              component={Link}
                              to={`/contests/${contestId}/problems/${problem.id}`}
                              sx={{
                                fontWeight: 600,
                                color: 'text.primary',
                                textDecoration: 'none',
                                // The whole row is the link.
                                '&::after': { content: '""', position: 'absolute', inset: 0 },
                              }}
                            >
                              {pick(problem.title, problem.title_vi)}
                            </Typography>
                            <Typography
                              variant="body2"
                              color="text.secondary"
                              sx={{ display: { xs: 'none', sm: 'block' } }}
                            >
                              {problem.code}
                            </Typography>
                            <Box sx={{ display: { md: 'none' }, typography: 'body2' }}>
                              <LevelBadge level={problem.level} />
                            </Box>
                          </Box>
                        </Box>
                      </TableCell>
                      <TableCell sx={{ display: { xs: 'none', md: 'table-cell' } }}>
                        <LevelBadge level={problem.level} />
                      </TableCell>
                      <TableCell
                        align="right"
                        className="tabular"
                        sx={{ display: { xs: 'none', sm: 'table-cell' } }}
                      >
                        {problem.solved_count} / {problem.attempted_count}
                      </TableCell>
                      <TableCell align="right" className="tabular" sx={{ whiteSpace: 'nowrap' }}>
                        <strong>{problem.points_earned}</strong> / {problem.max_points}
                      </TableCell>
                      <TableCell sx={{ px: { xs: 0.5, sm: 2 } }}>
                        {problem.is_complete && <SolvedMark />}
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
