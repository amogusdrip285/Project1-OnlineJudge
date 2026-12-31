import { fireEvent, screen, within } from '@testing-library/react'
import userEvent from '@testing-library/user-event'
import { http, HttpResponse } from 'msw'
import { describe, expect, it, vi } from 'vitest'

import { splitHint } from '../lib/hints'
import { db } from '../mocks/data'
import { ADMIN, renderApp, STUDENT } from './render'
import { server } from './setup'

type Submission = (typeof db.submissions)[number]
function addSubmission(fields: Partial<Submission>) {
  db.submissions.unshift({
    id: db.submissions.length + 1,
    user_id: STUDENT,
    polls: 9,
    contest_id: 1,
    problem_id: 1,
    problem_title: 'Four operations',
    problem_title_vi: '',
    language: 'cpp17',
    source_code: '',
    status: 'AC',
    score: 100,
    max_points: 100,
    tests_passed: 10,
    tests_total: 10,
    time_ms: 12,
    memory_kb: 3400,
    compile_output: null,
    username: 'student1',
    full_name: 'Nguyen Van A',
    created_at: new Date().toISOString(),
    judged_at: null,
    results: [],
    ...fields,
  })
}

describe('past submissions', () => {
  it('lists them from every contest and filters them', async () => {
    addSubmission({})
    addSubmission({
      contest_id: 9,
      problem_id: 5,
      problem_title: 'Prime number',
      status: 'TLE',
      tests_passed: 4,
    })
    renderApp('/submissions', STUDENT)
    expect(await screen.findByRole('row', { name: /Prime number Practice 4\/10/ })).toBeVisible()
    expect(screen.getByRole('row', { name: /Four operations C Basic/ })).toBeVisible()

    await userEvent.click(screen.getByRole('combobox', { name: 'Result' }))
    await userEvent.click(screen.getByRole('option', { name: 'Accepted' }))
    await vi.waitFor(() => expect(screen.queryByText('Prime number')).toBeNull())
    expect(screen.getByText('Four operations')).toBeVisible()
  })
  it('says where to start when there are none', async () => {
    renderApp('/submissions', STUDENT)
    expect(await screen.findByText('No submissions yet')).toBeVisible()
  })
})

describe('results of a problem', () => {
  const other = { user_id: ADMIN, username: 'binh', full_name: 'Tran Binh' }

  it('shows who tried it, and opens only what the reader may see', async () => {
    addSubmission({})
    addSubmission({ ...other, status: 'WA', tests_passed: 7, time_ms: 40 })
    renderApp('/contests/1/problems/1?tab=results', STUDENT)
    const theirs = await screen.findByRole('row', { name: /Tran Binh/ })
    expect(theirs).toHaveTextContent('7/10')
    expect(theirs).toHaveTextContent('40 ms')
    expect(within(theirs).queryByRole('link')).toBeNull()
    const mine = screen.getByRole('row', { name: /Nguyen Van A/ })
    expect(within(mine).getByRole('link')).toHaveAttribute('href', '/submissions/1')

    await userEvent.click(screen.getByRole('button', { name: /Wrong answer/ }))
    await vi.waitFor(() => expect(screen.queryByRole('row', { name: /Nguyen Van A/ })).toBeNull())
  })
  it('explains when the contest hides them', async () => {
    server.use(
      http.get('*/api/contests/1/problems/1/stats', () =>
        HttpResponse.json({ error: { code: 'LEADERBOARD_HIDDEN', message: '' } }, { status: 403 }),
      ),
    )
    renderApp('/contests/1/problems/1', STUDENT)
    fireEvent.click(await screen.findByRole('tab', { name: 'Everyone’s results' }))
    expect(await screen.findByText('Results are hidden in this contest')).toBeVisible()
  })
})

describe('hints', () => {
  it('are the quote at the end of a statement', () => {
    expect(splitHint('Add.\n\n> Use long.\n> Really.\n')).toEqual({
      body: 'Add.',
      hint: 'Use long.\nReally.',
    })
    expect(splitHint('> Quote first.\n\nThen text.').hint).toBeNull()
    expect(splitHint('> Only a quote').hint).toBeNull()
  })
  it('stay closed until asked for', async () => {
    db.problems[0].statement_md = 'Add two numbers.\n\n> Use a 64-bit type.'
    renderApp('/contests/1/problems/1', STUDENT)
    const button = await screen.findByRole('button', { name: 'Show a hint' })
    expect(screen.queryByText('Use a 64-bit type.')).toBeNull()
    await userEvent.click(button)
    expect(screen.getByText('Use a 64-bit type.')).toBeVisible()
  })
})

describe('language', () => {
  it('is Vietnamese until another one is chosen', async () => {
    const load = async () => {
      vi.resetModules()
      return (await import('../i18n')).default.language
    }
    localStorage.clear()
    expect(await load()).toBe('vi')
    localStorage.setItem('oj_ui_language', 'en')
    expect(await load()).toBe('en')
  })
})
