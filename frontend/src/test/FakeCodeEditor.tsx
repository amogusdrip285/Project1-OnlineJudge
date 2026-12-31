interface Props {
  value: string
  label: string
  onChange?: (value: string) => void
  readOnly?: boolean
}

/** Monaco needs a real browser (see e2e/); page tests type into a textarea. */
export const CodeEditor = ({ value, label, onChange, readOnly }: Props) => (
  <textarea
    aria-label={label}
    value={value}
    readOnly={readOnly}
    onChange={(event) => onChange?.(event.target.value)}
  />
)
