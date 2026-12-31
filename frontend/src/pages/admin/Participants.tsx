import PersonRemoveOutlined from '@mui/icons-material/PersonRemoveOutlined'
import {
  Alert,
  Autocomplete,
  Box,
  Button,
  IconButton,
  Stack,
  Table,
  TableBody,
  TableCell,
  TableContainer,
  TableRow,
  TextField,
  Tooltip,
  Typography,
} from '@mui/material'
import { keepPreviousData, useMutation, useQuery, useQueryClient } from '@tanstack/react-query'
import { useState } from 'react'
import { useTranslation } from 'react-i18next'

import { admin } from '../../api/endpoints'
import type { AdminUser } from '../../api/types'
import { useFeedback } from '../../components/feedback'
import { Pager, Sheet } from '../../components/lists'
import { EmptyState, ErrorState, ListSkeleton } from '../../components/states'
import { useDebounced, useListParams } from '../../lib/hooks'
import { ImportUsers } from './ImportUsers'

export function Participants({ contestId, isPublic }: { contestId: number; isPublic: boolean }) {
  const { t } = useTranslation()
  const { confirm, toast, toastError } = useFeedback()
  const client = useQueryClient()
  const { page, size, setPage, setSize } = useListParams(25)
  const [chosen, setChosen] = useState<AdminUser[]>([])
  const [text, setText] = useState('')
  const search = useDebounced(text)

  const query = useQuery({
    queryKey: ['admin', 'contest', contestId, 'participants', page, size],
    queryFn: ({ signal }) => admin.listParticipants(contestId, { page, size }, signal),
    placeholderData: keepPreviousData,
  })
  const options = useQuery({
    queryKey: ['admin', 'users', { page: 1, size: 20, search }],
    queryFn: ({ signal }) => admin.listUsers({ page: 1, size: 20, search }, signal),
  })
  const refresh = () =>
    void client.invalidateQueries({ queryKey: ['admin', 'contest', contestId, 'participants'] })
  const add = useMutation({
    mutationFn: () =>
      admin.addParticipants(
        contestId,
        chosen.map((user) => user.id),
      ),
    onSuccess: ({ added }) => {
      toast(t('participants.added', { count: added }))
      setChosen([])
      refresh()
    },
    onError: toastError,
  })
  const remove = async (user: AdminUser) => {
    const yes = await confirm({
      title: t('participants.removeTitle', { name: user.full_name }),
      body: t('participants.removeBody'),
      action: t('participants.remove'),
      danger: true,
    })
    if (!yes) return
    try {
      await admin.removeParticipant(contestId, user.id)
      refresh()
    } catch (error) {
      toastError(error)
    }
  }

  return (
    <Stack spacing={3}>
      {isPublic && <Alert severity="info">{t('participants.publicNote')}</Alert>}
      <Stack direction={{ xs: 'column', sm: 'row' }} spacing={1.5}>
        <Autocomplete
          multiple
          sx={{ flex: 1 }}
          options={options.data?.items ?? []}
          loading={options.isFetching}
          value={chosen}
          onChange={(_, value) => setChosen(value)}
          inputValue={text}
          onInputChange={(_, value) => setText(value)}
          getOptionLabel={(user) => `${user.full_name} (${user.username})`}
          getOptionKey={(user) => user.id}
          isOptionEqualToValue={(a, b) => a.id === b.id}
          filterOptions={(items) => items}
          filterSelectedOptions
          noOptionsText={t('participants.noUser')}
          renderInput={(props) => <TextField {...props} label={t('participants.find')} />}
        />
        <Box>
          <Button
            variant="contained"
            disabled={chosen.length === 0}
            loading={add.isPending}
            onClick={() => add.mutate()}
          >
            {t('participants.add')}
          </Button>
        </Box>
      </Stack>
      {query.isPending && <ListSkeleton />}
      {query.isError && <ErrorState error={query.error} onRetry={() => void query.refetch()} />}
      {query.data?.total === 0 && (
        <EmptyState title={t('participants.empty')}>{t('participants.emptyBody')}</EmptyState>
      )}
      {query.data && query.data.total > 0 && (
        <Box>
          <Sheet flush>
            <TableContainer>
              <Table size="small">
                <TableBody>
                  {query.data.items.map((user) => (
                    <TableRow key={user.id} sx={{ '&:last-child td': { border: 0 } }}>
                      <TableCell sx={{ fontWeight: 600 }}>{user.full_name}</TableCell>
                      <TableCell>{user.username}</TableCell>
                      <TableCell align="right">
                        <Tooltip title={t('participants.remove')}>
                          <IconButton
                            size="small"
                            aria-label={t('participants.removeName', { name: user.full_name })}
                            onClick={() => void remove(user)}
                          >
                            <PersonRemoveOutlined fontSize="small" />
                          </IconButton>
                        </Tooltip>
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
        </Box>
      )}
      <Sheet>
        <Typography variant="h2" sx={{ mb: 1 }}>
          {t('import.title')}
        </Typography>
        <ImportUsers contestId={contestId} />
      </Sheet>
    </Stack>
  )
}
