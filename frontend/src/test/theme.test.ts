import { describe, expect, it } from 'vitest'

import { ACCENTS, dark, darkAccents, light, lightAccents, SYNTAX } from '../theme/palette'

function luminance(hex: string) {
  const [r, g, b] = [1, 3, 5]
    .map((start) => parseInt(hex.slice(start, start + 2), 16) / 255)
    .map((value) => (value <= 0.04045 ? value / 12.92 : ((value + 0.055) / 1.055) ** 2.4))
  return 0.2126 * r + 0.7152 * g + 0.0722 * b
}
function contrast(a: string, b: string) {
  const [low, high] = [luminance(a), luminance(b)].sort((x, y) => x - y)
  return (high + 0.05) / (low + 0.05)
}

const AA = 4.5
describe.each([
  ['light', light, lightAccents, 1],
  ['dark', dark, darkAccents, 2],
] as const)('%s theme', (_name, base, accents, column) => {
  it('has readable text on every surface', () => {
    const tints = ACCENTS.map((name) => accents[name].soft)
    for (const surface of [base.page, base.paper, ...tints]) {
      expect(contrast(base.text, surface)).toBeGreaterThan(7)
      expect(contrast(base.muted, surface)).toBeGreaterThan(AA)
    }
  })
  it.each(ACCENTS)('has a readable %s', (name) => {
    const { main, soft, solid } = accents[name]
    expect(contrast('#ffffff', solid)).toBeGreaterThan(AA)
    for (const surface of [base.page, base.paper, soft]) {
      expect(contrast(main, surface)).toBeGreaterThan(AA)
    }
  })
  it('has readable code', () => {
    for (const entry of SYNTAX) {
      expect(contrast(`#${entry[column]}`, base.paper)).toBeGreaterThan(AA)
    }
  })
})
