import { Box } from '@mui/material'
import { useRef, useState, type KeyboardEvent, type PointerEvent, type ReactNode } from 'react'

const MIN = 25
const MAX = 70

interface SplitPaneProps {
  storageKey: string
  label: string
  left: ReactNode
  right: ReactNode
}

/** Two columns with a divider that can be dragged, or moved with the arrow keys. */
export function SplitPane({ storageKey, label, left, right }: SplitPaneProps) {
  const box = useRef<HTMLDivElement>(null)
  const [percent, setPercent] = useState(() => Number(localStorage.getItem(storageKey)) || 42)

  const move = (value: number) => {
    const next = Math.round(Math.min(MAX, Math.max(MIN, value)) * 10) / 10
    setPercent(next)
    localStorage.setItem(storageKey, String(next))
  }
  const onPointerMove = (event: PointerEvent<HTMLDivElement>) => {
    if (!box.current || !event.currentTarget.hasPointerCapture(event.pointerId)) return
    const { left: start, width } = box.current.getBoundingClientRect()
    move(((event.clientX - start) / width) * 100)
  }
  const onKeyDown = (event: KeyboardEvent) => {
    const step = { ArrowLeft: -2, ArrowRight: 2 }[event.key]
    if (step === undefined) return
    event.preventDefault()
    move(percent + step)
  }

  return (
    <Box ref={box} sx={{ display: 'flex', height: '100%', minHeight: 0 }}>
      <Box sx={{ width: `${percent}%`, minWidth: 0, overflow: 'auto' }}>{left}</Box>
      <Box
        role="separator"
        aria-orientation="vertical"
        aria-label={label}
        aria-valuenow={Math.round(percent)}
        aria-valuemin={MIN}
        aria-valuemax={MAX}
        tabIndex={0}
        onPointerDown={(event) => event.currentTarget.setPointerCapture(event.pointerId)}
        onPointerMove={onPointerMove}
        onKeyDown={onKeyDown}
        sx={{
          width: 9,
          flexShrink: 0,
          cursor: 'col-resize',
          touchAction: 'none',
          display: 'grid',
          placeItems: 'center',
          borderInline: '1px solid',
          borderColor: 'divider',
          bgcolor: 'background.default',
          transition: 'background-color .15s',
          '&:hover, &:active, &:focus-visible': { bgcolor: 'sky.deep' },
          '&::before': { content: '""', width: 3, height: 32, borderRadius: 2, bgcolor: 'divider' },
        }}
      />
      <Box sx={{ flex: 1, minWidth: 0, minHeight: 0 }}>{right}</Box>
    </Box>
  )
}
