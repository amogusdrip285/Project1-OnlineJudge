import { Button, MenuItem, Select, Stack } from '@mui/material'
import { useQuery } from '@tanstack/react-query'
import { useTranslation } from 'react-i18next'
import { Link } from 'react-router-dom'

import { historyQuery } from '../api/queries'
import { PageHeader, Pager, SearchBox, Sheet } from '../components/lists'
import { EmptyState, ErrorState, ListSkeleton } from '../components/states'
import { SubmissionsTable } from '../components/SubmissionsTable'
import { useListParams, useTitle } from '../lib/hooks'
import { LANGUAGES, languageLabel } from '../lib/languages'
import { VERDICTS } from '../lib/verdicts'

const LANGUAGE_KEYS = Object.keys(LANGUAGES)

/** Everything the user has submitted, in contests and in practice. */
export function HistoryPage() {
  const { t } = useTranslation()
  const { params, search, page, size, update, setPage, setSize } = useListParams(25)
  const known = (name: string, options: readonly string[]) => {
    const value = params.get(name) ?? ''
    return options.includes(value) ? value : ''
  }
  const status = known('status', VERDICTS)
  const language = known('language', LANGUAGE_KEYS)
  const query = useQuery(
    historyQuery({
      page,
      size,
      search,
      status: status || undefined,
      language: language || undefined,
    }),
  )
  const filtered = Boolean(search || status || language)
  useTitle(t('nav.submissions'))
  const select = { borderRadius: 99, bgcolor: 'background.paper', minWidth: 170 }

  return (
    <>
      <PageHeader accent="pink" title={t('nav.submissions')} description={t('history.lead')} />
      <Stack direction="row" sx={{ gap: 1.5, flexWrap: 'wrap', mb: 2.5 }}>
        <SearchBox
          value={search}
          onChange={(value) => update({ search: value })}
          label={t('problems.search')}
        />
        <Select
          value={status}
          displayEmpty
          onChange={(event) => update({ status: event.target.value })}
          inputProps={{ 'aria-label': t('submission.result') }}
          sx={select}
        >
          <MenuItem value="">{t('history.anyResult')}</MenuItem>
          {VERDICTS.map((option) => (
            <MenuItem key={option} value={option}>
              {t(`status.${option}`)}
            </MenuItem>
          ))}
        </Select>
        <Select
          value={language}
          displayEmpty
          onChange={(event) => update({ language: event.target.value })}
          inputProps={{ 'aria-label': t('submission.language') }}
          sx={select}
        >
          <MenuItem value="">{t('history.anyLanguage')}</MenuItem>
          {LANGUAGE_KEYS.map((option) => (
            <MenuItem key={option} value={option}>
              {languageLabel(option)}
            </MenuItem>
          ))}
        </Select>
      </Stack>
      {query.isPending && <ListSkeleton rows={6} />}
      {query.isError && <ErrorState error={query.error} onRetry={() => void query.refetch()} />}
      {query.data?.total === 0 && (
        <EmptyState
          title={t(filtered ? 'history.noMatch' : 'submissions.empty')}
          action={
            !filtered && (
              <Button component={Link} to="/roadmap" variant="contained">
                {t('home.openRoadmap')}
              </Button>
            )
          }
        >
          {t(filtered ? 'practice.noMatchBody' : 'history.emptyBody')}
        </EmptyState>
      )}
      {query.data && query.data.total > 0 && (
        <>
          <Sheet flush>
            <SubmissionsTable items={query.data.items} />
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
