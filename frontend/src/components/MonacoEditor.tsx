import { loader, Editor, type OnMount } from '@monaco-editor/react'
import { useColorScheme } from '@mui/material/styles'
import * as monaco from 'monaco-editor/editor/editor.api'
import 'monaco-editor/features/register.all'
import 'monaco-editor/languages/definitions/cpp/register'
import 'monaco-editor/languages/definitions/java/register'
import 'monaco-editor/languages/definitions/python/register'
import EditorWorker from 'monaco-editor/editor/editor.worker?worker'

import { dark, light, SYNTAX } from '../theme/palette'
import { MONO_FONT } from '../theme/theme'

// Bundled with the app: by default the loader downloads Monaco from a public CDN, which fails
// on a closed school network.
self.MonacoEnvironment = { getWorker: () => new EditorWorker() }
loader.config({ monaco })

const rules = (column: 1 | 2) =>
  SYNTAX.map((entry) => ({ token: entry[0], foreground: entry[column] }))

monaco.editor.defineTheme('oj-light', {
  base: 'vs',
  inherit: true,
  rules: rules(1),
  colors: {
    'editor.background': light.paper,
    'editor.foreground': light.text,
    'editorLineNumber.foreground': '#5f6988',
    'editorLineNumber.activeForeground': light.text,
    'editor.lineHighlightBackground': '#f1f4fd',
    'editor.lineHighlightBorder': '#00000000',
  },
})
monaco.editor.defineTheme('oj-dark', {
  base: 'vs-dark',
  inherit: true,
  rules: rules(2),
  colors: {
    'editor.background': dark.paper,
    'editor.foreground': dark.text,
    'editorCursor.foreground': '#8fb0ff',
    'editorLineNumber.foreground': '#7f889e',
    'editorLineNumber.activeForeground': dark.text,
    'editor.lineHighlightBackground': '#282c38',
    'editor.lineHighlightBorder': '#00000000',
    'editor.selectionBackground': '#3d4a73',
    'editorIndentGuide.background1': '#383d4c',
    'editorWidget.background': dark.raised,
    'editorBracketHighlight.foreground1': '#f2cd6f',
    'editorBracketHighlight.foreground2': '#c8adff',
    'editorBracketHighlight.foreground3': '#74d9e5',
  },
})

export interface CodeEditorProps {
  value: string
  language: string
  label: string
  onChange?: (value: string) => void
  onSubmit?: () => void
  onRun?: () => void
  readOnly?: boolean
}

export default function MonacoEditor(props: CodeEditorProps) {
  const { value, language, label, onChange, onSubmit, onRun, readOnly } = props
  const { mode, systemMode } = useColorScheme()
  const night = (mode === 'system' ? systemMode : mode) === 'dark'

  const onMount: OnMount = (editor) => {
    // Bubbles to the page, where the current handlers are.
    const send = (name: string) => () =>
      editor.getContainerDomNode().dispatchEvent(new CustomEvent(name, { bubbles: true }))
    if (onSubmit) editor.addCommand(monaco.KeyMod.CtrlCmd | monaco.KeyCode.Enter, send('oj-submit'))
    if (onRun) editor.addCommand(monaco.KeyMod.CtrlCmd | monaco.KeyCode.Quote, send('oj-run'))
  }

  return (
    <Editor
      value={value}
      language={language}
      theme={night ? 'oj-dark' : 'oj-light'}
      onChange={(next) => onChange?.(next ?? '')}
      onMount={onMount}
      loading={null}
      options={{
        ariaLabel: label,
        readOnly,
        domReadOnly: readOnly,
        fontFamily: MONO_FONT,
        fontSize: 14,
        lineHeight: 22,
        minimap: { enabled: false },
        overviewRulerLanes: 0,
        overviewRulerBorder: false,
        hideCursorInOverviewRuler: true,
        scrollBeyondLastLine: false,
        automaticLayout: true,
        tabSize: 4,
        padding: { top: 12, bottom: 12 },
        renderFinalNewline: 'on',
        renderLineHighlight: readOnly ? 'none' : 'line',
        smoothScrolling: true,
        fixedOverflowWidgets: true,
        scrollbar: { alwaysConsumeMouseWheel: false },
      }}
    />
  )
}
