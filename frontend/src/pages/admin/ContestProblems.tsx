import ContentPasteSearchRounded from '@mui/icons-material/ContentPasteSearchRounded'
import DeleteOutlineRounded from '@mui/icons-material/DeleteOutlineRounded'
import EditOutlined from '@mui/icons-material/EditOutlined'
import MoreVertRounded from '@mui/icons-material/MoreVertRounded'
import ReplayRounded from '@mui/icons-material/ReplayRounded'
import {
  Alert,
  Autocomplete,
  Box,
  Button,
  Dialog,
  DialogActions,
  DialogContent,
  DialogTitle,
  IconButton,
  ListItemIcon,
  Menu,
  MenuItem,
  Stack,
  Table,
  TableBody,
  TableCell,
  TableContainer,
  TableHead,
  TableRow,
  TextField,
  Typography,
} from '@mui/material'
import { useMutation, useQuery, useQueryClient } from '@tanstack/react-query'
import { useState, type FormEvent } from 'react'
import { useTranslation } from 'react-i18next'
import { Link, useNavigate } from 'react-router-dom'

import { admin } from '../../api/endpoints'
import type { AdminContestProblem, AdminProblemListItem } from '../../api/types'
import { Balloon } from '../../components/Balloon'
import { LevelBadge } from '../../components/badges'
import { useFeedback } from '../../components/feedback'
import { Sheet } from '../../components/lists'
import { EmptyState, ErrorState, ListSkeleton } from '../../components/states'
import { errorText } from '../../lib/errors'
import { useDebounced } from '../../lib/hooks'
import { useLocalized } from '../../lib/localized'

const DEFAULT_POINTS = 100

function AttachForm({
  contestId,
  attached,
}: {
  contestId: number
  attached: AdminContestProblem[]
}) {
  const { t } = useTranslation()
  const { pick } = useLocalized()
  const { toast } = useFeedback()
  const client = useQueryClient()
  const [text, setText] = useState('')
  const [problem, setProblem] = useState<AdminProblemListItem | null>(null)
  const [points, setPoints] = useState(String(DEFAULT_POINTS))
  const search = useDebounced(text)
  const options = useQuery({
    queryKey: ['admin', 'problems', { page: 1, size: 20, search }],
    queryFn: ({ signal }) => admin.listProblems({ page: 1, size: 20, search }, signal),
  })
  const mutation = useMutation({
    mutationFn: (choice: AdminProblemListItem) =>
      admin.attachProblem(contestId, {
        problem_id: choice.id,
        max_points: Number(points),
        order_index: Math.max(0, ...attached.map((item) => item.order_index)) + 1,
      }),
    onSuccess: () => {
      toast(t('admin.problemAdded'))
      setProblem(null)
      setText('')
      void client.invalidateQueries({ queryKey: ['admin', 'contest', contestId] })
      void client.invalidateQueries({ queryKey: ['contest', contestId] })
    },
  })
  const submit = (event: FormEvent) => {
    event.preventDefault()
    if (problem) mutation.mutate(problem)
  }
  const taken = new Set(attached.map((item) => item.problem_id))
  return (
    <Box component="form" onSubmit={submit} sx={{ mb: 3 }}>
      <Stack direction={{ xs: 'column', sm: 'row' }} spacing={1.5}>
        <Autocomplete
          sx={{ flex: 1 }}
          options={options.data?.items ?? []}
          loading={options.isFetching}
          value={problem}
          onChange={(_, value) => setProblem(value)}
          inputValue={text}
          onInputChange={(_, value) => setText(value)}
          getOptionLabel={(option) => option.code}
          getOptionKey={(option) => option.id}
          isOptionEqualToValue={(a, b) => a.id === b.id}
          getOptionDisabled={(option) => taken.has(option.id)}
          filterOptions={(items) => items}
          noOptionsText={t('admin.noProblemFound')}
          renderOption={({ key, ...props }, option) => (
            <Box component="li" key={key} {...props}>
              <Box>
                <Typography variant="body2" sx={{ fontWeight: 600 }}>
                  {pick(option.title, option.title_vi)}
                </Typography>
                <Typography variant="body2" color="text.secondary">
                  {option.code}
                </Typography>
              </Box>
            </Box>
          )}
          renderInput={(props) => <TextField {...props} label={t('admin.findProblem')} />}
        />
        <TextField
          type="number"
          label={t('problems.points')}
          value={points}
          onChange={(event) => setPoints(event.target.value)}
          required
          sx={{ width: { sm: 120 } }}
          slotProps={{ htmlInput: { min: 1, max: 10000 } }}
        />
        <Button type="submit" variant="contained" disabled={!problem} loading={mutation.isPending}>
          {t('admin.addProblem')}
        </Button>
      </Stack>
      {mutation.isError && (
        <Alert severity="error" sx={{ mt: 1.5 }}>
          {errorText(mutation.error)}
        </Alert>
      )}
    </Box>
  )
}

function EditDialog({
  contestId,
  problem,
  onClose,
}: {
  contestId: number
  problem: AdminContestProblem
  onClose: () => void
}) {
  const { t } = useTranslation()
  const { pick } = useLocalized()
  const client = useQueryClient()
  const [points, setPoints] = useState(String(problem.max_points))
  const [order, setOrder] = useState(String(problem.order_index))
  const mutation = useMutation({
    mutationFn: () =>
      admin.updateContestProblem(contestId, problem.problem_id, {
        max_points: Number(points),
        order_index: Number(order),
      }),
    onSuccess: () => {
      void client.invalidateQueries({ queryKey: ['admin', 'contest', contestId] })
      void client.invalidateQueries({ queryKey: ['contest', contestId] })
      onClose()
    },
  })
  return (
    <Dialog open onClose={onClose} maxWidth="xs" fullWidth>
      <form
        onSubmit={(event) => {
          event.preventDefault()
          mutation.mutate()
        }}
      >
        <DialogTitle>{pick(problem.title, problem.title_vi)}</DialogTitle>
        <DialogContent>
          <Stack spacing={2.5} sx={{ pt: 1 }}>
            {mutation.isError && <Alert severity="error">{errorText(mutation.error)}</Alert>}
            <TextField
              type="number"
              label={t('problems.points')}
              value={points}
              onChange={(event) => setPoints(event.target.value)}
              required
              slotProps={{ htmlInput: { min: 1, max: 10000 } }}
            />
            <TextField
              type="number"
              label={t('admin.order')}
              value={order}
              onChange={(event) => setOrder(event.target.value)}
              required
              helperText={t('admin.orderHint')}
              slotProps={{ htmlInput: { min: 0, max: 100000 } }}
            />
            {problem.submission_count > 0 && points !== String(problem.max_points) && (
              <Alert severity="warning">{t('admin.pointsWarning')}</Alert>
            )}
          </Stack>
        </DialogContent>
        <DialogActions sx={{ px: 3, pb: 2.5 }}>
          <Button onClick={onClose}>{t('actions.cancel')}</Button>
          <Button type="submit" variant="contained" loading={mutation.isPending}>
            {t('actions.save')}
          </Button>
        </DialogActions>
      </form>
    </Dialog>
  )
}

export function ContestProblems({ contestId }: { contestId: number }) {
  const { t } = useTranslation()
  const { pick } = useLocalized()
  const { confirm, toast, toastError } = useFeedback()
  const client = useQueryClient()
  const navigate = useNavigate()
  const [menu, setMenu] = useState<{ anchor: HTMLElement; problem: AdminContestProblem } | null>(
    null,
  )
  const [editing, setEditing] = useState<AdminContestProblem | null>(null)
  const query = useQuery({
    queryKey: ['admin', 'contest', contestId, 'problems'],
    queryFn: ({ signal }) => admin.listContestProblems(contestId, signal),
  })
  if (query.isPending) return <ListSkeleton />
  if (query.isError) return <ErrorState error={query.error} onRetry={() => void query.refetch()} />

  const refresh = () => {
    void client.invalidateQueries({ queryKey: ['admin', 'contest', contestId] })
    void client.invalidateQueries({ queryKey: ['contest', contestId] })
  }
  const act = async (action: (problem: AdminContestProblem) => Promise<void>) => {
    const problem = menu!.problem
    setMenu(null)
    try {
      await action(problem)
    } catch (error) {
      toastError(error)
    }
  }
  const rejudge = (problem: AdminContestProblem) =>
    confirm({
      title: t('rejudge.allTitle', { count: problem.submission_count }),
      body: t('rejudge.allBody', { title: pick(problem.title, problem.title_vi) }),
      action: t('rejudge.action'),
    }).then(async (yes) => {
      if (!yes) return
      const { count } = await admin.rejudgeProblem(contestId, problem.problem_id)
      toast(t('rejudge.startedCount', { count }), 'info')
      refresh()
    })
  const plagiarism = async (problem: AdminContestProblem) => {
    const { job_id } = await admin.startPlagiarism(contestId, problem.problem_id)
    navigate(`/admin/plagiarism/${job_id}`, { state: { title: problem.title, contestId } })
  }
  const detach = (problem: AdminContestProblem) =>
    confirm({
      title: t('admin.detachTitle', { title: pick(problem.title, problem.title_vi) }),
      body: t('admin.detachBody', { count: problem.submission_count }),
      action: t('admin.detach'),
      danger: true,
    }).then(async (yes) => {
      if (!yes) return
      await admin.detachProblem(contestId, problem.problem_id)
      toast(t('admin.detached'))
      refresh()
    })

  return (
    <>
      <AttachForm contestId={contestId} attached={query.data} />
      {query.data.length === 0 ? (
        <EmptyState
          title={t('admin.contestEmpty')}
          action={
            <Button component={Link} to="/admin/problems/new" variant="outlined">
              {t('admin.newProblem')}
            </Button>
          }
        >
          {t('admin.contestEmptyBody')}
        </EmptyState>
      ) : (
        <Sheet flush>
          <TableContainer>
            <Table>
              <TableHead>
                <TableRow>
                  <TableCell>{t('problems.problem')}</TableCell>
                  <TableCell>{t('problems.level')}</TableCell>
                  <TableCell align="right">{t('problems.points')}</TableCell>
                  <TableCell align="right">{t('admin.tests')}</TableCell>
                  <TableCell align="right">{t('tabs.submissions')}</TableCell>
                  <TableCell>
                    <span className="visually-hidden">{t('admin.actions')}</span>
                  </TableCell>
                </TableRow>
              </TableHead>
              <TableBody>
                {query.data.map((problem, index) => (
                  <TableRow key={problem.problem_id} sx={{ '&:last-child td': { border: 0 } }}>
                    <TableCell>
                      <Stack direction="row" sx={{ gap: 2, alignItems: 'center' }}>
                        <Balloon position={index + 1} size={28} />
                        <Box>
                          <Typography
                            component={Link}
                            to={`/admin/problems/${problem.problem_id}`}
                            sx={{ fontWeight: 600, color: 'text.primary' }}
                          >
                            {pick(problem.title, problem.title_vi)}
                          </Typography>
                          <Typography variant="body2" color="text.secondary">
                            {problem.code}
                          </Typography>
                        </Box>
                      </Stack>
                    </TableCell>
                    <TableCell>
                      <LevelBadge level={problem.level} />
                    </TableCell>
                    <TableCell align="right" className="tabular">
                      {problem.max_points}
                    </TableCell>
                    <TableCell
                      align="right"
                      className="tabular"
                      sx={{ color: problem.testcase_count ? undefined : 'error.main' }}
                    >
                      {problem.testcase_count || t('admin.noTests')}
                    </TableCell>
                    <TableCell align="right" className="tabular">
                      {problem.submission_count}
                    </TableCell>
                    <TableCell align="right" padding="checkbox">
                      <IconButton
                        aria-label={t('admin.actionsFor', {
                          title: pick(problem.title, problem.title_vi),
                        })}
                        onClick={(event) => setMenu({ anchor: event.currentTarget, problem })}
                      >
                        <MoreVertRounded />
                      </IconButton>
                    </TableCell>
                  </TableRow>
                ))}
              </TableBody>
            </Table>
          </TableContainer>
        </Sheet>
      )}
      <Menu anchorEl={menu?.anchor} open={menu !== null} onClose={() => setMenu(null)}>
        <MenuItem
          onClick={() => {
            setEditing(menu!.problem)
            setMenu(null)
          }}
        >
          <ListItemIcon>
            <EditOutlined fontSize="small" />
          </ListItemIcon>
          {t('admin.editPoints')}
        </MenuItem>
        <MenuItem disabled={!menu?.problem.submission_count} onClick={() => void act(rejudge)}>
          <ListItemIcon>
            <ReplayRounded fontSize="small" />
          </ListItemIcon>
          {t('rejudge.all')}
        </MenuItem>
        <MenuItem disabled={!menu?.problem.submission_count} onClick={() => void act(plagiarism)}>
          <ListItemIcon>
            <ContentPasteSearchRounded fontSize="small" />
          </ListItemIcon>
          {t('plagiarism.check')}
        </MenuItem>
        <MenuItem onClick={() => void act(detach)}>
          <ListItemIcon>
            <DeleteOutlineRounded fontSize="small" />
          </ListItemIcon>
          {t('admin.detach')}
        </MenuItem>
      </Menu>
      {editing && (
        <EditDialog contestId={contestId} problem={editing} onClose={() => setEditing(null)} />
      )}
    </>
  )
}
