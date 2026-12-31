import {
  Box,
  Table,
  TableBody,
  TableCell,
  TableContainer,
  TableHead,
  TableRow,
  Tooltip,
  Typography,
} from '@mui/material'
import { useQuery } from '@tanstack/react-query'
import { useTranslation } from 'react-i18next'

import { leaderboardQuery } from '../../api/queries'
import { useUser } from '../../auth/AuthContext'
import { Balloon } from '../../components/Balloon'
import { Pager, Sheet } from '../../components/lists'
import { EmptyState, ErrorState, ListSkeleton } from '../../components/states'
import { formatDateTime, formatNumber } from '../../lib/format'
import { cellState } from '../../lib/leaderboard'
import { useListParams } from '../../lib/hooks'

const CELL_COLOR = { full: 'success', partial: 'warning', zero: 'error' } as const

export function LeaderboardTab({ contestId }: { contestId: number }) {
  const { t, i18n } = useTranslation()
  const user = useUser()
  const { page, size, setPage, setSize } = useListParams(50)
  const query = useQuery(leaderboardQuery(contestId, { page, size }))
  if (query.isPending) return <ListSkeleton rows={8} />
  if (query.isError) return <ErrorState error={query.error} onRetry={() => void query.refetch()} />
  const { problems, items, total } = query.data
  if (total === 0) {
    return <EmptyState title={t('leaderboard.empty')}>{t('leaderboard.emptyBody')}</EmptyState>
  }
  return (
    <>
      <Sheet flush>
        <TableContainer>
          <Table sx={{ '& td, & th': { px: 1.5 } }}>
            <TableHead>
              <TableRow>
                <TableCell align="right" sx={{ width: 56 }}>
                  {t('leaderboard.rank')}
                </TableCell>
                <TableCell
                  sx={{
                    position: { sm: 'sticky' },
                    left: 0,
                    zIndex: 1,
                    bgcolor: 'background.paper',
                  }}
                >
                  {t('submission.student')}
                </TableCell>
                <TableCell align="right">{t('leaderboard.total')}</TableCell>
                <TableCell align="right">{t('leaderboard.solved')}</TableCell>
                {problems.map((problem, index) => (
                  <TableCell key={problem.problem_id} align="center">
                    <Tooltip
                      title={t('leaderboard.problem', {
                        code: problem.code,
                        max: problem.max_points,
                      })}
                    >
                      <Box sx={{ display: 'inline-block' }}>
                        <Balloon position={index + 1} size={24} />
                        <span className="visually-hidden">{problem.code}</span>
                      </Box>
                    </Tooltip>
                  </TableCell>
                ))}
              </TableRow>
            </TableHead>
            <TableBody>
              {items.map((row) => {
                const mine = row.user.id === user.id
                const background = mine ? 'primary.light' : 'background.paper'
                return (
                  <TableRow
                    key={row.user.id}
                    aria-current={mine || undefined}
                    sx={{ bgcolor: background, '&:last-child td': { border: 0 } }}
                  >
                    <TableCell align="right" className="tabular" sx={{ fontWeight: 700 }}>
                      {row.rank}
                    </TableCell>
                    <TableCell
                      sx={{
                        position: { sm: 'sticky' },
                        left: 0,
                        zIndex: 1,
                        bgcolor: background,
                        minWidth: 170,
                      }}
                    >
                      <Typography variant="body2" sx={{ fontWeight: 600 }}>
                        {row.user.full_name}
                        {mine && ` (${t('leaderboard.you')})`}
                      </Typography>
                      <Typography variant="body2" color="text.secondary">
                        {row.user.username}
                      </Typography>
                    </TableCell>
                    <TableCell align="right" className="tabular">
                      <Tooltip
                        title={
                          row.last_improvement_at
                            ? t('leaderboard.reachedAt', {
                                time: formatDateTime(row.last_improvement_at, i18n.language),
                              })
                            : ''
                        }
                      >
                        <strong>{formatNumber(row.total_score, i18n.language)}</strong>
                      </Tooltip>
                    </TableCell>
                    <TableCell align="right" className="tabular">
                      {row.solved_count}
                    </TableCell>
                    {row.cells.map((cell, index) => {
                      const state = cellState(cell.score, cell.attempts, problems[index].max_points)
                      return (
                        <TableCell
                          key={cell.problem_id}
                          align="center"
                          className="tabular"
                          sx={{ minWidth: 62 }}
                        >
                          {state !== 'none' && (
                            <Tooltip title={t('leaderboard.attempts', { count: cell.attempts })}>
                              <Box
                                component="span"
                                sx={{
                                  display: 'inline-block',
                                  minWidth: 44,
                                  px: 0.75,
                                  py: 0.25,
                                  borderRadius: 1,
                                  fontWeight: 600,
                                  color: `${CELL_COLOR[state]}.main`,
                                  bgcolor: `color-mix(in srgb, var(--mui-palette-${CELL_COLOR[state]}-main) 15%, transparent)`,
                                }}
                              >
                                {cell.score}
                              </Box>
                            </Tooltip>
                          )}
                        </TableCell>
                      )
                    })}
                  </TableRow>
                )
              })}
            </TableBody>
          </Table>
        </TableContainer>
      </Sheet>
      <Pager page={page} size={size} total={total} onPage={setPage} onSize={setSize} />
    </>
  )
}
