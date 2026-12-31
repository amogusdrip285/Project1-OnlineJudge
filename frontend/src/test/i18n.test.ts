import { describe, expect, it } from 'vitest'

import en from '../i18n/en.json'
import vi from '../i18n/vi.json'

type Tree = { [key: string]: string | Tree }

function flatten(tree: Tree, prefix = ''): Map<string, string> {
  const all = new Map<string, string>()
  for (const [key, value] of Object.entries(tree)) {
    if (typeof value === 'string') all.set(prefix + key, value)
    else for (const [path, text] of flatten(value, `${prefix}${key}.`)) all.set(path, text)
  }
  return all
}

const texts = { en: flatten(en), vi: flatten(vi) }
const sources = import.meta.glob<string>(['../**/*.{ts,tsx}', '!./**'], {
  query: '?raw',
  import: 'default',
  eager: true,
})
const base = (key: string) => key.replace(/_(zero|one|other)$/, '')
const variables = (text: string) => [...text.matchAll(/{{(\w+)}}/g)].map((match) => match[1]).sort()

describe('translations', () => {
  it('have the same keys in both languages', () => {
    const keys = (language: 'en' | 'vi') =>
      [...new Set([...texts[language].keys()].map(base))].sort()
    expect(keys('vi')).toEqual(keys('en'))
  })
  it('use the same variables in both languages', () => {
    for (const [key, text] of texts.vi) {
      expect(variables(text), key).toEqual(variables(texts.en.get(key) ?? ''))
    }
  })
  it('exist for every key in the code', () => {
    const groups = new Set([...texts.en.keys()].map((key) => key.split('.')[0]))
    const known = new Set([...texts.en.keys()].map(base))
    const missing = new Set<string>()
    for (const source of Object.values(sources)) {
      // Any quoted 'group.key' counts, so keys inside conditions are found as well.
      for (const [, key] of source.matchAll(/'([a-z]+\.[A-Za-z_.]+)'/g)) {
        if (groups.has(key.split('.')[0]) && !known.has(key)) missing.add(key)
      }
    }
    expect([...missing]).toEqual([])
  })
})
