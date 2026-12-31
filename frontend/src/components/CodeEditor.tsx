import { Box, Skeleton } from '@mui/material'
import { lazy, Suspense, useEffect, useRef } from 'react'

import { useEvent } from '../lib/hooks'
import type { CodeEditorProps } from './MonacoEditor'

const MonacoEditor = lazy(() => import('./MonacoEditor'))

/** The code editor, loaded only on pages that need it. */
export function CodeEditor(props: CodeEditorProps & { height?: number | string }) {
  const { height = '100%', ...editor } = props
  const box = useRef<HTMLDivElement>(null)
  const submit = useEvent(() => props.onSubmit?.())
  const run = useEvent(() => props.onRun?.())

  useEffect(() => {
    const element = box.current
    if (!element) return
    const onSubmit = () => submit()
    const onRun = () => run()
    element.addEventListener('oj-submit', onSubmit)
    element.addEventListener('oj-run', onRun)
    return () => {
      element.removeEventListener('oj-submit', onSubmit)
      element.removeEventListener('oj-run', onRun)
    }
  }, [submit, run])

  return (
    <Box ref={box} sx={{ height, minHeight: 0 }}>
      <Suspense fallback={<Skeleton variant="rectangular" width="100%" height="100%" />}>
        <MonacoEditor {...editor} />
      </Suspense>
    </Box>
  )
}
