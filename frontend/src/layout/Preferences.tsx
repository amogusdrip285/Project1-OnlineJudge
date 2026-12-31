import DarkModeOutlined from '@mui/icons-material/DarkModeOutlined'
import LightModeOutlined from '@mui/icons-material/LightModeOutlined'
import { Button, IconButton, Tooltip } from '@mui/material'
import { useColorScheme } from '@mui/material/styles'
import { useTranslation } from 'react-i18next'

export function ThemeToggle() {
  const { t } = useTranslation()
  const { mode, systemMode, setMode } = useColorScheme()
  const dark = (mode === 'system' ? systemMode : mode) === 'dark'
  const label = t(dark ? 'preferences.useLight' : 'preferences.useDark')
  return (
    <Tooltip title={label}>
      <IconButton
        color="inherit"
        aria-label={label}
        onClick={() => setMode(dark ? 'light' : 'dark')}
      >
        {dark ? <LightModeOutlined /> : <DarkModeOutlined />}
      </IconButton>
    </Tooltip>
  )
}

/** Shows the language you would switch to, in that language. */
export function LanguageToggle() {
  const { i18n } = useTranslation()
  const next = i18n.language === 'vi' ? 'en' : 'vi'
  return (
    <Button color="inherit" lang={next} onClick={() => void i18n.changeLanguage(next)}>
      {next === 'vi' ? 'Tiếng Việt' : 'English'}
    </Button>
  )
}
