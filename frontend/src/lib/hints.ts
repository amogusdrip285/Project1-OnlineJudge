/** A quote (`> …`) at the very end of a statement is a hint. The page keeps it closed until the
 *  reader asks for it. */
export function splitHint(statement: string): { body: string; hint: string | null } {
  const lines = statement.trimEnd().split('\n')
  let start = lines.length
  while (start > 0 && lines[start - 1].startsWith('>')) start--
  if (start === lines.length || start === 0) return { body: statement, hint: null }
  return {
    body: lines.slice(0, start).join('\n').trimEnd(),
    hint: lines
      .slice(start)
      .map((line) => line.replace(/^> ?/, ''))
      .join('\n'),
  }
}
