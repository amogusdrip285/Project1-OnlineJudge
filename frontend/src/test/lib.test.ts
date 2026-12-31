import { describe, expect, it } from 'vitest'

import { balloonColor, problemLetter } from '../lib/balloons'
import { diffRows } from '../lib/diff'
import { loadDraft, saveDraft } from '../lib/drafts'
import { formatMemory, fromLocalInput, splitDuration, toLocalInput } from '../lib/format'
import { heatmapDays } from '../lib/heatmap'
import { cellState } from '../lib/leaderboard'
import { previewOf } from '../lib/roadmap'
import { safeNext } from '../lib/safeNext'
import { topicProblems } from './topic'

describe('balloons', () => {
  it('names problems like spreadsheet columns', () => {
    expect([1, 2, 26, 27, 52, 53].map(problemLetter)).toEqual(['A', 'B', 'Z', 'AA', 'AZ', 'BA'])
  })
  it('repeats colours after ten problems', () => {
    expect(balloonColor(11)).toBe(balloonColor(1))
    expect(balloonColor(2)).not.toBe(balloonColor(1))
  })
})

describe('roadmap preview', () => {
  const shown = (solved: string) => previewOf(topicProblems(solved)).map((problem) => problem.id)

  it('shows the next four unsolved problems', () => {
    expect(shown('......')).toEqual([1, 2, 3, 4])
    expect(shown('x.x....')).toEqual([2, 4, 5, 6])
  })
  it('does not add solved problems while three are unsolved', () => {
    expect(shown('x.x..')).toEqual([2, 4, 5])
  })
  it('fills up with solved problems when fewer than three are left', () => {
    expect(shown('xx.x.x')).toEqual([3, 5, 1, 2])
    expect(shown('xxxxx')).toEqual([1, 2, 3, 4])
    expect(shown('.')).toEqual([1])
  })
})

describe('format', () => {
  it('splits a duration into days and a clock', () => {
    expect(splitDuration(((2 * 24 + 3) * 3600 + 4 * 60 + 5) * 1000)).toEqual({
      days: 2,
      clock: '03:04:05',
    })
    expect(splitDuration(-1)).toEqual({ days: 0, clock: '00:00:00' })
  })
  it('shows memory in the unit that fits', () => {
    expect([null, 900, 3400].map(formatMemory)).toEqual(['–', '900 KB', '3.3 MB'])
  })
  it('round-trips times through a datetime-local field', () => {
    const iso = '2026-10-05T06:30:00.000Z'
    expect(fromLocalInput(toLocalInput(iso))).toBe(iso)
    expect(fromLocalInput('')).toBeNull()
  })
})

describe('diffRows', () => {
  it('ignores what the judge ignores', () => {
    expect(diffRows('1 \n2\n', '1\r\n2').some(({ left }) => left.changed)).toBe(false)
  })
  it('puts a changed line next to the expected one', () => {
    expect(diffRows('a\nb\nc', 'a\nx\nc')[1]).toEqual({
      left: { text: 'b', changed: true },
      right: { text: 'x', changed: true },
    })
  })
  it('leaves a gap for missing and extra lines', () => {
    expect(diffRows('a\nb', 'a')[1].right.text).toBeNull()
    expect(diffRows('a', 'a\nb')[1].left.text).toBeNull()
  })
})

describe('cellState', () => {
  it.each([
    [0, 0, 'none'],
    [0, 2, 'zero'],
    [50, 1, 'partial'],
    [100, 3, 'full'],
  ])('score %i after %i attempts is %s', (score, attempts, state) => {
    expect(cellState(score, attempts, 100)).toBe(state)
  })
})

describe('safeNext', () => {
  it.each([
    '//evil.example',
    'https://evil.example',
    '/\\evil.example',
    'javascript:alert(1)',
    'http://',
    '/login',
    null,
  ])('refuses %s', (next) => expect(safeNext(next)).toBe('/'))
  it('keeps a path of this site', () => {
    expect(safeNext('/contests/1?tab=leaderboard')).toBe('/contests/1?tab=leaderboard')
  })
})

describe('drafts', () => {
  it('never shows a draft to another user', () => {
    const key = { userId: 1, contestId: 1, problemId: 1, language: 'c11' } as const
    saveDraft(key, 'mine')
    expect(loadDraft(key)).toBe('mine')
    expect(loadDraft({ ...key, userId: 2 })).toBeNull()
    expect(loadDraft({ ...key, language: 'cpp17' })).toBeNull()
  })
})

describe('heatmapDays', () => {
  it('ends today and fills the days without submissions', () => {
    const days = heatmapDays([{ date: '2026-10-04', count: 3 }], '2026-10-05')
    expect(days).toHaveLength(90)
    expect(days.at(-1)).toEqual({ date: '2026-10-05', count: 0, weekday: 0 })
    expect(days.at(-2)?.count).toBe(3)
  })
})
