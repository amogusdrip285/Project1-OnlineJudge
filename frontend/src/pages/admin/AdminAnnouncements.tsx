import DeleteOutlineRounded from '@mui/icons-material/DeleteOutlineRounded'
import {
  Alert,
  Box,
  Button,
  IconButton,
  Stack,
  TextField,
  Tooltip,
  Typography,
} from '@mui/material'
import { useMutation, useQuery, useQueryClient } from '@tanstack/react-query'
import { useState, type FormEvent } from 'react'
import { useTranslation } from 'react-i18next'

import { admin } from '../../api/endpoints'
import { announcementsQuery } from '../../api/queries'
import type { Announcement } from '../../api/types'
import { useFeedback } from '../../components/feedback'
import { Sheet } from '../../components/lists'
import { Markdown } from '../../components/Markdown'
import { errorText } from '../../lib/errors'
import { formatDateTime } from '../../lib/format'

export function AdminAnnouncements({ contestId }: { contestId: number }) {
  const { t, i18n } = useTranslation()
  const { confirm, toast, toastError } = useFeedback()
  const client = useQueryClient()
  const [title, setTitle] = useState('')
  const [body, setBody] = useState('')
  const query = useQuery(announcementsQuery(contestId))
  const refresh = () =>
    void client.invalidateQueries({ queryKey: ['contest', contestId, 'announcements'] })
  const post = useMutation({
    mutationFn: () => admin.createAnnouncement(contestId, { title: title.trim(), body_md: body }),
    onSuccess: () => {
      toast(t('announcements.posted'))
      setTitle('')
      setBody('')
      refresh()
    },
  })
  const remove = async (item: Announcement) => {
    const yes = await confirm({
      title: t('announcements.deleteTitle', { title: item.title }),
      body: t('announcements.deleteBody'),
      action: t('actions.delete'),
      danger: true,
    })
    if (!yes) return
    try {
      await admin.deleteAnnouncement(item.id)
      refresh()
    } catch (error) {
      toastError(error)
    }
  }
  return (
    <Stack spacing={3}>
      <Sheet>
        <Stack
          component="form"
          spacing={2}
          sx={{ maxWidth: 720 }}
          onSubmit={(event: FormEvent) => {
            event.preventDefault()
            post.mutate()
          }}
        >
          <Typography variant="h2">{t('announcements.write')}</Typography>
          {post.isError && <Alert severity="error">{errorText(post.error)}</Alert>}
          <TextField
            label={t('admin.title')}
            value={title}
            onChange={(event) => setTitle(event.target.value)}
            required
            slotProps={{ htmlInput: { maxLength: 200 } }}
          />
          <TextField
            label={t('announcements.message')}
            value={body}
            onChange={(event) => setBody(event.target.value)}
            required
            multiline
            minRows={3}
            maxRows={12}
            helperText={t('admin.markdownHint')}
            slotProps={{ htmlInput: { maxLength: 20000 } }}
          />
          <Box>
            <Button type="submit" variant="contained" loading={post.isPending}>
              {t('announcements.post')}
            </Button>
          </Box>
        </Stack>
      </Sheet>
      {query.data?.map((item) => (
        <Sheet key={item.id}>
          <Stack direction="row" sx={{ justifyContent: 'space-between', alignItems: 'flex-start' }}>
            <Box>
              <Typography variant="h3">{item.title}</Typography>
              <Typography variant="body2" color="text.secondary">
                {formatDateTime(item.created_at, i18n.language)}
              </Typography>
            </Box>
            <Tooltip title={t('actions.delete')}>
              <IconButton
                aria-label={t('announcements.deleteTitle', { title: item.title })}
                onClick={() => void remove(item)}
              >
                <DeleteOutlineRounded />
              </IconButton>
            </Tooltip>
          </Stack>
          <Box sx={{ mt: 1.5 }}>
            <Markdown>{item.body_md}</Markdown>
          </Box>
        </Sheet>
      ))}
    </Stack>
  )
}
