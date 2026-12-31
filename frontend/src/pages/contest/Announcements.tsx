import CampaignOutlined from '@mui/icons-material/CampaignOutlined'
import CloseRounded from '@mui/icons-material/CloseRounded'
import { Badge, Box, Button, Drawer, IconButton, Stack, Typography } from '@mui/material'
import { useQuery } from '@tanstack/react-query'
import { useEffect, useRef, useState } from 'react'
import { useTranslation } from 'react-i18next'

import { announcementsQuery } from '../../api/queries'
import type { Announcement } from '../../api/types'
import { useFeedback } from '../../components/feedback'
import { Markdown } from '../../components/Markdown'
import { EmptyState } from '../../components/states'
import { formatDateTime } from '../../lib/format'
import { useEvent } from '../../lib/hooks'

const newestId = (items: Announcement[]) => Math.max(0, ...items.map((item) => item.id))

/** F13: a button with the number of unread notes, a panel with all of them, and a toast when
 *  one arrives while the page is open. */
export function Announcements({ contestId }: { contestId: number }) {
  const { t, i18n } = useTranslation()
  const { toast } = useFeedback()
  const storageKey = `oj_announcements_seen:${contestId}`
  const [seen, setSeen] = useState(() => Number(localStorage.getItem(storageKey)) || 0)
  const [open, setOpen] = useState(false)
  const { data } = useQuery(announcementsQuery(contestId))
  const newest = data ? newestId(data) : null
  const previous = useRef<number | null>(null)

  const announce = useEvent((id: number) => {
    const item = data?.find((entry) => entry.id === id)
    if (item) toast(t('announcements.new', { title: item.title }), 'info')
  })
  useEffect(() => {
    if (newest === null) return
    if (previous.current !== null && newest > previous.current) announce(newest)
    previous.current = newest
  }, [newest, announce])

  const unread = data?.filter((item) => item.id > seen).length ?? 0
  const show = () => {
    setOpen(true)
    if (newest) {
      setSeen(newest)
      localStorage.setItem(storageKey, String(newest))
    }
  }

  return (
    <>
      <Badge badgeContent={unread} color="error">
        <Button variant="outlined" color="inherit" startIcon={<CampaignOutlined />} onClick={show}>
          {t('announcements.title')}
        </Button>
      </Badge>
      <Drawer
        anchor="right"
        open={open}
        onClose={() => setOpen(false)}
        slotProps={{
          paper: {
            sx: { width: 'min(440px, 100vw)', p: 3 },
            'aria-label': t('announcements.title'),
          },
        }}
      >
        <Stack
          direction="row"
          sx={{ justifyContent: 'space-between', alignItems: 'center', mb: 2 }}
        >
          <Typography variant="h2">{t('announcements.title')}</Typography>
          <IconButton onClick={() => setOpen(false)} aria-label={t('actions.close')} edge="end">
            <CloseRounded />
          </IconButton>
        </Stack>
        {data?.length ? (
          data.map((item) => (
            <Box
              component="article"
              key={item.id}
              sx={{ py: 2, borderTop: '1px solid', borderColor: 'divider' }}
            >
              <Typography variant="h4" component="h3">
                {item.title}
              </Typography>
              <Typography variant="body2" color="text.secondary" sx={{ mb: 1 }}>
                {formatDateTime(item.created_at, i18n.language)}
              </Typography>
              <Markdown>{item.body_md}</Markdown>
            </Box>
          ))
        ) : (
          <EmptyState title={t('announcements.empty')}>{t('announcements.emptyBody')}</EmptyState>
        )}
      </Drawer>
    </>
  )
}
