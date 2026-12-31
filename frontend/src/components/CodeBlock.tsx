import CheckRounded from '@mui/icons-material/CheckRounded'
import ContentCopyRounded from '@mui/icons-material/ContentCopyRounded'
import { Box, IconButton, Stack, Tooltip, Typography } from '@mui/material'
import { useEffect, useState } from 'react'
import { useTranslation } from 'react-i18next'

async function copyText(text: string) {
  if (navigator.clipboard) return navigator.clipboard.writeText(text)
  // Plain http on a school network has no clipboard API.
  const area = document.createElement('textarea')
  area.value = text
  document.body.append(area)
  area.select()
  document.execCommand('copy')
  area.remove()
}

export function CopyButton({ text, label }: { text: string; label: string }) {
  const { t } = useTranslation()
  const [copied, setCopied] = useState(false)
  useEffect(() => {
    if (!copied) return
    const timer = setTimeout(() => setCopied(false), 1500)
    return () => clearTimeout(timer)
  }, [copied])
  return (
    <Tooltip title={copied ? t('actions.copied') : label}>
      <IconButton
        size="small"
        aria-label={copied ? t('actions.copied') : label}
        onClick={() => void copyText(text).then(() => setCopied(true))}
      >
        {copied ? (
          <CheckRounded fontSize="small" color="success" />
        ) : (
          <ContentCopyRounded fontSize="small" />
        )}
      </IconButton>
    </Tooltip>
  )
}

interface CodeBlockProps {
  title: string
  text: string
  copyLabel?: string
  maxHeight?: number
}

export function CodeBlock({ title, text, copyLabel, maxHeight = 320 }: CodeBlockProps) {
  return (
    <Box
      sx={{
        border: '1px solid',
        borderColor: 'divider',
        borderRadius: 1,
        bgcolor: 'background.default',
        minWidth: 0,
      }}
    >
      <Stack
        direction="row"
        sx={{
          justifyContent: 'space-between',
          alignItems: 'center',
          pl: 1.5,
          pr: 0.5,
          minHeight: 36,
        }}
      >
        <Typography variant="body2" sx={{ fontWeight: 600 }}>
          {title}
        </Typography>
        {copyLabel && <CopyButton text={text} label={copyLabel} />}
      </Stack>
      <Box
        component="pre"
        tabIndex={0}
        sx={{
          m: 0,
          px: 1.5,
          pb: 1.25,
          fontSize: '0.8125rem',
          lineHeight: 1.55,
          overflow: 'auto',
          maxHeight,
        }}
      >
        {text || ' '}
      </Box>
    </Box>
  )
}
