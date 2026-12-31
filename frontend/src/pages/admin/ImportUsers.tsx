import DownloadRounded from '@mui/icons-material/DownloadRounded'
import UploadFileRounded from '@mui/icons-material/UploadFileRounded'
import { Alert, AlertTitle, Box, Button, Stack, Typography } from '@mui/material'
import { useMutation, useQueryClient } from '@tanstack/react-query'
import { useTranslation } from 'react-i18next'

import { admin } from '../../api/endpoints'
import { FilePicker } from '../../components/FilePicker'
import { errorText } from '../../lib/errors'
import { downloadBlob } from '../../lib/download'

const TEMPLATE = '\ufeffusername,full_name,password\r\n20261234,Nguyễn Văn A,change-me-1\r\n'

/** F6: a class from a CSV file; with `contestId` everyone in it also joins that contest. */
export function ImportUsers({ contestId }: { contestId?: number }) {
  const { t } = useTranslation()
  const client = useQueryClient()
  const mutation = useMutation({
    mutationFn: (file: File) => admin.importUsers(file, contestId),
    onSuccess: () => void client.invalidateQueries({ queryKey: ['admin'] }),
  })
  const result = mutation.data
  return (
    <Box>
      <Typography color="text.secondary" sx={{ mb: 2, maxWidth: '65ch' }}>
        {t(contestId ? 'import.leadContest' : 'import.lead')}
      </Typography>
      <Stack direction="row" sx={{ gap: 1.5, flexWrap: 'wrap' }}>
        <FilePicker
          accept=".csv,text/csv"
          onPick={(file) => mutation.mutate(file)}
          loading={mutation.isPending}
          icon={<UploadFileRounded />}
        >
          {t('import.choose')}
        </FilePicker>
        <Button
          startIcon={<DownloadRounded />}
          onClick={() => downloadBlob(new Blob([TEMPLATE], { type: 'text/csv' }), 'students.csv')}
        >
          {t('import.template')}
        </Button>
      </Stack>
      <Box role="status" sx={{ mt: mutation.isIdle ? 0 : 2 }}>
        {mutation.isError && <Alert severity="error">{errorText(mutation.error)}</Alert>}
        {result && result.errors.length === 0 && (
          <Alert severity="success">
            {t('import.done', { created: result.created, existing: result.existing })}
            {contestId !== undefined &&
              ` ${t('import.joined', { count: result.added_to_contest })}`}
          </Alert>
        )}
        {result && result.errors.length > 0 && (
          <Alert severity="error">
            <AlertTitle>{t('import.failed')}</AlertTitle>
            <Box component="ul" sx={{ m: 0, pl: 2.5, maxHeight: 220, overflow: 'auto' }}>
              {result.errors.map((item) => (
                <li key={`${item.line}-${item.reason}`}>
                  {t('import.line', { line: item.line, reason: item.reason })}
                </li>
              ))}
            </Box>
          </Alert>
        )}
      </Box>
    </Box>
  )
}
