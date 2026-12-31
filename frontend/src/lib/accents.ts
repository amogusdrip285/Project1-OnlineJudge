import { ACCENTS, type AccentName } from '../theme/palette'

/** The same text always gets the same colour. */
export function accentFor(text: string): AccentName {
  let hash = 0
  for (const letter of text) hash = (hash * 31 + letter.codePointAt(0)!) >>> 0
  return ACCENTS[hash % ACCENTS.length]
}

/** Levels of the roadmap start at 0; their balloon has the same colour. */
export const levelAccent = (position: number): AccentName => ACCENTS[position % ACCENTS.length]
