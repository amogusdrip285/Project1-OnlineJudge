import { diffArrays } from 'diff'

export interface DiffLine {
  text: string | null
  changed: boolean
}

/** Same rule as the judge: trailing spaces and trailing empty lines don't matter. */
export const normalizeOutput = (text: string) =>
  text
    .replace(/\r\n/g, '\n')
    .replace(/[ \t]+$/gm, '')
    .replace(/\n+$/, '')

const toLines = (text: string) => normalizeOutput(text).split('\n')

export function diffRows(expected: string, output: string): { left: DiffLine; right: DiffLine }[] {
  const rows: { left: DiffLine; right: DiffLine }[] = []
  const parts = diffArrays(toLines(expected), toLines(output))
  for (let index = 0; index < parts.length; index++) {
    const part = parts[index]
    if (!part.added && !part.removed) {
      for (const text of part.value) {
        rows.push({ left: { text, changed: false }, right: { text, changed: false } })
      }
      continue
    }
    const next = parts[index + 1]
    const paired = part.removed ? next?.added : next?.removed
    if (paired) index++
    const removed = part.removed ? part.value : paired ? next.value : []
    const added = part.added ? part.value : paired ? next.value : []
    for (let line = 0; line < Math.max(removed.length, added.length); line++) {
      rows.push({
        left: { text: removed[line] ?? null, changed: true },
        right: { text: added[line] ?? null, changed: true },
      })
    }
  }
  return rows
}
