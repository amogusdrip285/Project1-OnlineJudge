/** Colours of the app. The dark set follows the dark themes programmers read code in all day
 *  (One Dark, Tokyo Night, Catppuccin): neutral greys that get lighter as a surface comes closer,
 *  off-white text, and soft pastel accents. Contrast is checked in src/test/theme.test.ts. */
export interface Accent {
  /** Text and icons, readable on `soft` and on the page. */
  main: string
  /** Tinted background. */
  soft: string
  /** Cover of a page or an emblem; its text is white. */
  solid: string
}

/** Same order as the balloons (lib/balloons.ts), so a level keeps one colour everywhere. */
export const ACCENTS = [
  'red',
  'yellow',
  'blue',
  'green',
  'pink',
  'purple',
  'orange',
  'teal',
] as const
export type AccentName = (typeof ACCENTS)[number]

export const lightAccents: Record<AccentName, Accent> = {
  red: { main: '#b3212c', soft: '#ffe0e1', solid: '#c2323c' },
  yellow: { main: '#775200', soft: '#ffedb5', solid: '#8f6100' },
  blue: { main: '#2543cf', soft: '#dfe7ff', solid: '#2d53e0' },
  green: { main: '#0b623e', soft: '#cff2df', solid: '#14784b' },
  pink: { main: '#a51c66', soft: '#ffdcec', solid: '#c22a78' },
  purple: { main: '#6330c4', soft: '#e9dfff', solid: '#6c3dd6' },
  orange: { main: '#974006', soft: '#ffe2ca', solid: '#b84f0c' },
  teal: { main: '#0a5f6d', soft: '#c9f0f5', solid: '#0b7383' },
}

export const darkAccents: Record<AccentName, Accent> = {
  red: { main: '#ff959c', soft: '#472a32', solid: '#8a3540' },
  yellow: { main: '#f2cd6f', soft: '#40371f', solid: '#6e551b' },
  blue: { main: '#8fb0ff', soft: '#293557', solid: '#33498f' },
  green: { main: '#8fd9a0', soft: '#213e31', solid: '#24654a' },
  pink: { main: '#ff9fca', soft: '#48293e', solid: '#86325f' },
  purple: { main: '#c8adff', soft: '#392f56', solid: '#533c99' },
  orange: { main: '#ffb07a', soft: '#483322', solid: '#824823' },
  teal: { main: '#74d9e5', soft: '#1c3e46', solid: '#1f6170' },
}

export const light = {
  page: '#f4f6fd',
  paper: '#ffffff',
  text: '#17214a',
  muted: '#4d5882',
  line: '#d8dff0',
}

export const dark = {
  page: '#14161d',
  paper: '#1d2029',
  raised: '#282c38',
  text: '#e6e9f0',
  muted: '#b0b7c9',
  line: '#383d4c',
}

/** Editor colours: [token, light, dark]. */
export const SYNTAX: [string, string, string][] = [
  ['comment', '5d6a86', '8b95ab'],
  ['keyword', '7a30c9', 'c8adff'],
  ['keyword.directive', 'a51c66', 'ff9fca'],
  ['string', '0b623e', '9fdb8f'],
  ['string.escape', '0a5f6d', '74d9e5'],
  ['number', '974006', 'ffb07a'],
  ['type', '0a5f6d', 'f2cd6f'],
  ['annotation', 'a51c66', 'ff9fca'],
  ['identifier', '17214a', 'e6e9f0'],
  ['delimiter', '4d5882', 'b0b7c9'],
]
