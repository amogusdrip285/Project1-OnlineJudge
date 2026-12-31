import SearchRounded from '@mui/icons-material/SearchRounded'
import {
  Box,
  InputAdornment,
  MenuItem,
  Pagination,
  Select,
  Stack,
  TextField,
  Typography,
} from '@mui/material'
import { useEffect, useState, type ReactNode } from 'react'
import { useTranslation } from 'react-i18next'

import type { AccentName } from '../theme/palette'
import { Cover } from './Cover'
import { PAGE_SIZES, useDebounced, useEvent } from '../lib/hooks'

interface PagerProps {
  page: number
  size: number
  total: number
  onPage: (page: number) => void
  onSize?: (size: number) => void
}

export function Pager({ page, size, total, onPage, onSize }: PagerProps) {
  const { t } = useTranslation()
  if (total <= PAGE_SIZES[0]) return null
  const pages = Math.max(1, Math.ceil(total / size))
  return (
    <Stack
      direction="row"
      sx={{
        alignItems: 'center',
        justifyContent: 'space-between',
        flexWrap: 'wrap',
        gap: 1.5,
        pt: 2,
      }}
    >
      <Stack direction="row" spacing={1.5} sx={{ alignItems: 'center' }}>
        <Typography variant="body2" color="text.secondary" className="tabular">
          {t('pager.range', {
            from: Math.min(total, (page - 1) * size + 1),
            to: Math.min(total, page * size),
            total,
          })}
        </Typography>
        {onSize && (
          <Select
            variant="standard"
            value={size}
            onChange={(event) => onSize(Number(event.target.value))}
            inputProps={{ 'aria-label': t('pager.rowsPerPage') }}
            sx={{ typography: 'body2' }}
          >
            {PAGE_SIZES.map((option) => (
              <MenuItem key={option} value={option}>
                {t('pager.rows', { count: option })}
              </MenuItem>
            ))}
          </Select>
        )}
      </Stack>
      <Pagination
        count={pages}
        page={Math.min(page, pages)}
        onChange={(_, value) => onPage(value)}
      />
    </Stack>
  )
}

interface SearchBoxProps {
  value: string
  onChange: (value: string) => void
  label: string
}

/** Types freely, reports the value after a short pause. */
export function SearchBox({ value, onChange, label }: SearchBoxProps) {
  const [text, setText] = useState(value)
  const settled = useDebounced(text)
  const report = useEvent((next: string) => {
    if (next.trim() !== value) onChange(next.trim())
  })
  useEffect(() => report(settled), [settled, report])
  return (
    <TextField
      type="search"
      value={text}
      onChange={(event) => setText(event.target.value)}
      placeholder={label}
      slotProps={{
        htmlInput: { 'aria-label': label, maxLength: 100 },
        input: {
          startAdornment: (
            <InputAdornment position="start">
              <SearchRounded fontSize="small" />
            </InputAdornment>
          ),
          sx: { borderRadius: 99, bgcolor: 'background.paper' },
        },
      }}
      sx={{ width: { xs: '100%', sm: 280 } }}
    />
  )
}

interface PageHeaderProps {
  /** Colour of the cover. Without it the header is plain. */
  accent?: AccentName
  title: ReactNode
  description?: ReactNode
  actions?: ReactNode
}

export function PageHeader({ accent, title, description, actions }: PageHeaderProps) {
  const header = (
    <Stack
      direction={{ xs: 'column', md: 'row' }}
      sx={{
        justifyContent: 'space-between',
        alignItems: { md: 'flex-end' },
        gap: 2,
        mb: accent ? 0 : 3,
      }}
    >
      <Box sx={{ minWidth: 0 }}>
        <Typography variant="h1">{title}</Typography>
        {description && (
          <Typography
            color={accent ? 'inherit' : 'text.secondary'}
            component="div"
            sx={{ mt: 0.75, maxWidth: '65ch' }}
          >
            {description}
          </Typography>
        )}
      </Box>
      {actions && (
        <Stack direction="row" sx={{ gap: 1, flexWrap: 'wrap', flexShrink: 0 }}>
          {actions}
        </Stack>
      )}
    </Stack>
  )
  if (!accent) return header
  return (
    <Box sx={{ mb: 3 }}>
      <Cover accent={accent} balloons={!actions}>
        {header}
      </Cover>
    </Box>
  )
}

/** The white sheet that tables and forms sit on. */
export function Sheet({ children, flush }: { children: ReactNode; flush?: boolean }) {
  return (
    <Box
      sx={{
        bgcolor: 'background.paper',
        border: '1px solid',
        borderColor: 'divider',
        borderRadius: 2,
        p: flush ? 0 : { xs: 2, sm: 3 },
        overflow: 'hidden',
      }}
    >
      {children}
    </Box>
  )
}
