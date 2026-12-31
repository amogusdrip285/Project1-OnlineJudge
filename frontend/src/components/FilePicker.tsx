import { Button } from '@mui/material'
import { useRef, type ReactNode } from 'react'

interface FilePickerProps {
  accept: string
  onPick: (file: File) => void
  children: ReactNode
  loading?: boolean
  icon?: ReactNode
}

export function FilePicker({ accept, onPick, children, loading, icon }: FilePickerProps) {
  const input = useRef<HTMLInputElement>(null)
  return (
    <>
      <Button
        variant="outlined"
        loading={loading}
        startIcon={icon}
        onClick={() => input.current?.click()}
      >
        {children}
      </Button>
      <input
        ref={input}
        type="file"
        accept={accept}
        hidden
        onChange={(event) => {
          const file = event.target.files?.[0]
          event.target.value = '' // picking the same (fixed) file again must work
          if (file) onPick(file)
        }}
      />
    </>
  )
}
