import { Autocomplete, MenuItem, Select, Stack, TextField } from '@mui/material'
import { useQuery } from '@tanstack/react-query'
import { useTranslation } from 'react-i18next'

import { practiceQuery } from '../api/queries'
import { PracticeList } from '../components/PracticeList'
import { PageHeader, Pager, SearchBox } from '../components/lists'
import { EmptyState, ErrorState, ListSkeleton } from '../components/states'
import { useListParams, useTitle } from '../lib/hooks'
import { useLocalized } from '../lib/localized'

const LEVELS = ['easy', 'medium', 'hard']

export function PracticePage() {
  const { t } = useTranslation()
  const { params, search, page, size, update, setPage, setSize } = useListParams(25)
  const { tagName } = useLocalized()
  const tag = params.get('tag') ?? ''
  const rawLevel = params.get('level') ?? ''
  const level = LEVELS.includes(rawLevel) ? rawLevel : ''
  const query = useQuery(practiceQuery({ page, size, search, tag, level }))
  const filtered = Boolean(search || tag || level)
  useTitle(t('nav.practice'))

  return (
    <>
      <PageHeader accent="green" title={t('practice.title')} description={t('practice.lead')} />
      <Stack direction="row" sx={{ gap: 1.5, flexWrap: 'wrap', mb: 2.5 }}>
        <SearchBox
          value={search}
          onChange={(value) => update({ search: value })}
          label={t('problems.search')}
        />
        <Select
          value={level}
          displayEmpty
          onChange={(event) => update({ level: event.target.value })}
          inputProps={{ 'aria-label': t('problems.level') }}
          sx={{ borderRadius: 99, bgcolor: 'background.paper', minWidth: 140 }}
        >
          <MenuItem value="">{t('practice.anyLevel')}</MenuItem>
          {LEVELS.map((option) => (
            <MenuItem key={option} value={option}>
              {t(`level.${option}`)}
            </MenuItem>
          ))}
        </Select>
        <Autocomplete
          options={query.data?.tags ?? []}
          value={tag || null}
          onChange={(_, value) => update({ tag: value })}
          getOptionLabel={tagName}
          isOptionEqualToValue={(option, value) => option === value}
          renderInput={(props) => (
            <TextField
              {...props}
              placeholder={t('practice.anyTopic')}
              slotProps={{
                htmlInput: { ...props.inputProps, 'aria-label': t('practice.topic') },
              }}
            />
          )}
          sx={{
            width: { xs: '100%', sm: 260 },
            '& .MuiOutlinedInput-root': { borderRadius: 99, bgcolor: 'background.paper' },
          }}
        />
      </Stack>
      {query.isPending && <ListSkeleton rows={6} />}
      {query.isError && <ErrorState error={query.error} onRetry={() => void query.refetch()} />}
      {query.data?.total === 0 && (
        <EmptyState title={t(filtered ? 'practice.noMatch' : 'practice.empty')}>
          {t(filtered ? 'practice.noMatchBody' : 'practice.emptyBody')}
        </EmptyState>
      )}
      {query.data && query.data.total > 0 && (
        <>
          <PracticeList problems={query.data.items} />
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
