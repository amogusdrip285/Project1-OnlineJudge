import {
  Table,
  TableBody,
  TableCell,
  TableContainer,
  TableHead,
  TableRow,
  Typography,
} from '@mui/material'
import { useTranslation } from 'react-i18next'
import { Link } from 'react-router-dom'

import type { SubmissionListItem } from '../api/types'
import { formatDateTime, formatMemory, formatTime } from '../lib/format'
import { languageLabel } from '../lib/languages'
import { useLocalized } from '../lib/localized'
import { PRACTICE_CODE } from '../lib/roadmap'
import { StatusBadge } from './badges'
import { TestsPassed } from './TestsPassed'

interface Row extends SubmissionListItem {
  username?: string
  full_name?: string
  contest_code?: string
  contest_title?: string
}

const wideOnly = { whiteSpace: 'nowrap', display: { xs: 'none', md: 'table-cell' } }

export function SubmissionsTable({ items, showUser }: { items: Row[]; showUser?: boolean }) {
  const { t, i18n } = useTranslation()
  const { pick } = useLocalized()
  return (
    <TableContainer>
      <Table>
        <TableHead>
          <TableRow>
            <TableCell>{t('submission.result')}</TableCell>
            {showUser && <TableCell>{t('submission.student')}</TableCell>}
            <TableCell>{t('problems.problem')}</TableCell>
            <TableCell>{t('submission.tests')}</TableCell>
            <TableCell align="right" sx={wideOnly}>
              {t('submission.score')}
            </TableCell>
            <TableCell sx={wideOnly}>{t('submission.language')}</TableCell>
            <TableCell align="right" sx={wideOnly}>
              {t('submission.time')}
            </TableCell>
            <TableCell align="right" sx={wideOnly}>
              {t('submission.memory')}
            </TableCell>
            <TableCell>{t('submission.submittedAt')}</TableCell>
          </TableRow>
        </TableHead>
        <TableBody>
          {items.map((item) => (
            <TableRow
              key={item.id}
              hover
              sx={{ position: 'relative', '&:last-child td': { border: 0 } }}
            >
              <TableCell>
                <Typography
                  component={Link}
                  to={`/submissions/${item.id}`}
                  variant="body2"
                  sx={{
                    textDecoration: 'none',
                    '&::after': { content: '""', position: 'absolute', inset: 0 },
                  }}
                >
                  <StatusBadge status={item.status} />
                </Typography>
              </TableCell>
              {showUser && (
                <TableCell sx={{ whiteSpace: 'nowrap' }}>
                  {item.full_name}
                  <Typography variant="body2" color="text.secondary">
                    {item.username}
                  </Typography>
                </TableCell>
              )}
              <TableCell sx={{ minWidth: 180 }}>
                <Typography variant="body2" sx={{ fontWeight: 600 }}>
                  {pick(item.problem_title, item.problem_title_vi)}
                </Typography>
                {item.contest_title && (
                  <Typography variant="caption" color="text.secondary">
                    {item.contest_code === PRACTICE_CODE ? t('nav.practice') : item.contest_title}
                  </Typography>
                )}
              </TableCell>
              <TableCell>
                <TestsPassed item={item} />
              </TableCell>
              <TableCell align="right" className="tabular" sx={wideOnly}>
                <strong>{item.score}</strong> / {item.max_points}
              </TableCell>
              <TableCell sx={wideOnly}>{languageLabel(item.language)}</TableCell>
              <TableCell align="right" className="tabular" sx={wideOnly}>
                {formatTime(item.time_ms)}
              </TableCell>
              <TableCell align="right" className="tabular" sx={wideOnly}>
                {formatMemory(item.memory_kb)}
              </TableCell>
              <TableCell sx={{ whiteSpace: 'nowrap' }}>
                {formatDateTime(item.created_at, i18n.language)}
              </TableCell>
            </TableRow>
          ))}
        </TableBody>
      </Table>
    </TableContainer>
  )
}
