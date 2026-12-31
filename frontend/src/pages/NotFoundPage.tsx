import { Box, Button } from '@mui/material'
import { useTranslation } from 'react-i18next'
import { Link } from 'react-router-dom'

import { Balloon } from '../components/Balloon'
import { EmptyState } from '../components/states'
import { useTitle } from '../lib/hooks'

export function NotFoundPage() {
  const { t } = useTranslation()
  useTitle(t('notFound.title'))
  return (
    <Box sx={{ pt: 6 }}>
      <Box sx={{ display: 'flex', justifyContent: 'center' }}>
        <Balloon position={3} level={0} size={72} label="?" />
      </Box>
      <EmptyState
        title={t('notFound.title')}
        action={
          <Button component={Link} to="/contests" variant="contained">
            {t('notFound.action')}
          </Button>
        }
      >
        {t('notFound.body')}
      </EmptyState>
    </Box>
  )
}
