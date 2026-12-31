import { fireEvent, screen, waitFor, within } from '@testing-library/react'
import userEvent from '@testing-library/user-event'
import { http, HttpResponse } from 'msw'
import { describe, expect, it } from 'vitest'

import { TOKEN_KEY } from '../api/client'
import i18n from '../i18n'
import { ADMIN, renderApp, STUDENT } from './render'
import { server } from './setup'
import { topicProblems } from './topic'

describe('signing in', () => {
  it('goes back to the page that asked for it', async () => {
    renderApp('/contests/1')
    await userEvent.type(await screen.findByLabelText('Username'), 'student1')
    await userEvent.type(screen.getByLabelText('Password'), 'wrong')
    await userEvent.click(screen.getByRole('button', { name: 'Sign in' }))
    expect(await screen.findByText('Wrong username or password.')).toBeInTheDocument()

    await userEvent.clear(screen.getByLabelText('Password'))
    await userEvent.type(screen.getByLabelText('Password'), '123456')
    await userEvent.click(screen.getByRole('button', { name: 'Sign in' }))
    expect(await screen.findByRole('heading', { name: 'C Basic, week 1' })).toBeInTheDocument()
  })
  it('shows the front page to visitors', async () => {
    renderApp('/')
    expect(await screen.findByRole('heading', { level: 1 })).toHaveTextContent(
      'Learn programming by solving problems',
    )
  })
  it('asks again when the session has ended', async () => {
    localStorage.setItem(TOKEN_KEY, 'expired')
    renderApp('/contests')
    expect(await screen.findByLabelText('Username')).toBeInTheDocument()
    expect(localStorage.getItem(TOKEN_KEY)).toBeNull()
  })
})

describe('creating an account', () => {
  const fill = async (label: string | RegExp, text: string) => {
    await userEvent.clear(screen.getByLabelText(label))
    await userEvent.type(screen.getByLabelText(label), text)
  }
  const send = () => userEvent.click(screen.getByRole('button', { name: 'Sign up' }))

  it('signs the new student in and goes back to the page they wanted', async () => {
    renderApp('/login?next=%2Fcontests%2F1')
    await userEvent.click(await screen.findByRole('link', { name: 'Sign up' }))
    await screen.findByRole('heading', { name: 'Create an account' })
    await fill('Full name', 'Lê Thị Bình')
    await fill('Username', 'binh.le')
    await fill('Email', 'binh@school.edu.vn')
    await fill('Password', 'secret123')
    await send()
    expect(await screen.findByRole('heading', { name: 'C Basic, week 1' })).toBeInTheDocument()
  })
  it('says what is wrong with each field and sends nothing', async () => {
    renderApp('/register')
    await screen.findByRole('heading', { name: 'Create an account' })
    await fill('Username', 'a b')
    await fill('Email', 'binh@school')
    await fill('Password', '123')
    await send()
    expect(screen.getByLabelText('Full name')).toHaveAccessibleDescription('Enter your full name.')
    expect(screen.getByLabelText('Full name')).toHaveFocus()
    expect(screen.getByLabelText('Username')).toBeInvalid()
    expect(screen.getByLabelText('Email')).toHaveAccessibleDescription(/isn’t valid/)
    expect(screen.getByLabelText('Password')).toBeInvalid()
    expect(localStorage.getItem(TOKEN_KEY)).toBeNull()
  })
  it('shows a taken email next to the email', async () => {
    server.use(
      http.post('*/api/auth/register', () =>
        HttpResponse.json({ error: { code: 'EMAIL_TAKEN', message: '' } }, { status: 409 }),
      ),
    )
    renderApp('/register')
    await screen.findByRole('heading', { name: 'Create an account' })
    await fill('Full name', 'A')
    await fill('Username', 'someone')
    await fill('Email', 'used@school.edu.vn')
    await fill('Password', 'secret123')
    await send()
    await waitFor(() =>
      expect(screen.getByLabelText('Email')).toHaveAccessibleDescription(/already has an account/),
    )
    expect(screen.getByLabelText('Email')).toHaveFocus()
  })
})

describe('contest', () => {
  it('lists problems and filters them', async () => {
    renderApp('/contests/1', STUDENT)
    expect(await screen.findByRole('link', { name: /Maximum of three/ })).toBeInTheDocument()
    await userEvent.type(screen.getByRole('searchbox'), 'zzz')
    expect(await screen.findByText('Nothing matches “zzz”')).toBeInTheDocument()
  })
  it('keeps the problems closed before the start', async () => {
    renderApp('/contests/2', STUDENT)
    expect(await screen.findByText('This contest hasn’t started')).toBeInTheDocument()
  })
  it('says so when the contest does not exist', async () => {
    renderApp('/contests/999', STUDENT)
    expect(await screen.findByText('Page not found')).toBeInTheDocument()
  })
})

describe('problem', () => {
  const editor = () => screen.findByLabelText<HTMLTextAreaElement>('Code editor')

  it('submits, follows the judging and updates the score', async () => {
    renderApp('/contests/1/problems/2', STUDENT)
    fireEvent.change(await editor(), { target: { value: 'int main() {}' } })
    await userEvent.click(screen.getByRole('button', { name: 'Submit' }))
    expect(await screen.findByText('Accepted', undefined, { timeout: 8000 })).toBeInTheDocument()
    expect(screen.getByText(/10 of 10 tests passed/)).toBeInTheDocument()
    await waitFor(() => expect(screen.getAllByText(/100 of 100 points/).length).toBeGreaterThan(0))
  })
  it('runs code on the sample without submitting', async () => {
    renderApp('/contests/1/problems/2', STUDENT)
    await editor()
    await userEvent.click(screen.getByRole('button', { name: 'Run' }))
    expect(
      await screen.findByText('Matches the sample output.', undefined, { timeout: 5000 }),
    ).toBeInTheDocument()
  })
  it('keeps the draft after leaving the page', async () => {
    const first = renderApp('/contests/1/problems/2', STUDENT)
    fireEvent.change(await editor(), { target: { value: '// half done' } })
    first.unmount()
    renderApp('/contests/1/problems/2', STUDENT)
    expect((await editor()).value).toBe('// half done')
  })
  it('counts down when the student submits too fast', async () => {
    server.use(
      http.post('*/submit', () =>
        HttpResponse.json(
          { error: { code: 'RATE_LIMITED', message: 'Please wait 3 s before submitting again' } },
          { status: 429 },
        ),
      ),
    )
    renderApp('/contests/1/problems/2', STUDENT)
    await editor()
    await userEvent.click(screen.getByRole('button', { name: 'Submit' }))
    expect(await screen.findByRole('button', { name: 'Wait 3 s' })).toBeDisabled()
  })
})

describe('roadmap', () => {
  it('opens the level that is in progress and lets you pick another', async () => {
    renderApp('/roadmap', STUDENT)
    expect(await screen.findByRole('heading', { name: 'Level 0: First programs' })).toBeVisible()
    expect(screen.getByRole('link', { name: 'Start with Uppercase text' })).toBeInTheDocument()
    await userEvent.click(screen.getByRole('link', { name: /Next steps/ }))
    expect(await screen.findByRole('heading', { name: 'Level 1: Next steps' })).toBeVisible()
    expect(screen.getByRole('link', { name: 'Prime number' })).toBeInTheDocument()
  })
  it('steps through its problems and back, in Vietnamese', async () => {
    await i18n.changeLanguage('vi')
    renderApp('/roadmap', STUDENT)
    await userEvent.click(await screen.findByRole('link', { name: 'Đổi sang chữ hoa' }))
    expect(await screen.findByRole('heading', { name: 'Đổi sang chữ hoa' })).toBeInTheDocument()
    await userEvent.click(await screen.findByRole('link', { name: 'Bài tiếp theo' }))
    expect(await screen.findByRole('heading', { name: 'Số nguyên tố' })).toBeInTheDocument()
    await userEvent.click(screen.getByRole('link', { name: 'Lộ trình' }))
    expect(await screen.findByRole('heading', { level: 1, name: 'Lộ trình' })).toBeInTheDocument()
  })
  it('shows a few unsolved problems of a topic, and all of them on request', async () => {
    const heading = { title: 'Loops', title_vi: 'Vòng lặp', description: '', description_vi: '' }
    const topic = { ...heading, slug: 'loops', problems: topicProblems('x.......') }
    const level = { ...heading, position: 0, groups: [{ ...heading, topics: [topic] }] }
    server.use(
      http.get('*/api/roadmap', () => HttpResponse.json({ contest_id: 1, levels: [level] })),
    )
    const first = renderApp('/roadmap', STUDENT)
    const list = () => screen.findByRole('list', { name: 'Problems about Loops' })
    const shown = async () =>
      within(await list())
        .getAllByRole('link')
        .map((link) => link.textContent)
    expect(await shown()).toEqual(['Problem 2', 'Problem 3', 'Problem 4', 'Problem 5'])

    // The title of the topic opens it, and it is still open after coming back.
    await userEvent.click(screen.getByRole('button', { name: 'Loops' }))
    expect(await shown()).toHaveLength(8)
    first.unmount()
    renderApp('/roadmap', STUDENT)
    expect(await shown()).toHaveLength(8)

    await userEvent.click(screen.getByRole('button', { name: 'Show less: Loops' }))
    expect(await shown()).toHaveLength(4)
    await userEvent.click(screen.getByRole('button', { name: 'Show 4 more problems: Loops' }))
    expect(await shown()).toHaveLength(8)
  })
  it('says so when no library has been loaded', async () => {
    server.use(http.get('*/api/roadmap', () => HttpResponse.json({ contest_id: null, levels: [] })))
    renderApp('/roadmap', STUDENT)
    expect(await screen.findByText('The roadmap isn’t ready yet')).toBeInTheDocument()
  })
})

describe('other pages', () => {
  it('filters practice problems by topic', async () => {
    renderApp('/practice', STUDENT)
    expect(await screen.findByRole('link', { name: /Uppercase text/ })).toBeInTheDocument()
  })
  it('hides the admin area from students and shows it to admins', async () => {
    const student = renderApp('/admin/users', STUDENT)
    expect(await screen.findByText('Page not found')).toBeInTheDocument()
    student.unmount()
    renderApp('/', ADMIN)
    const menu = await screen.findAllByRole('navigation')
    expect(within(menu[0]).getByText('Manage contests')).toBeInTheDocument()
  })
  it('speaks Vietnamese', async () => {
    await i18n.changeLanguage('vi')
    renderApp('/contests/1', STUDENT)
    expect(await screen.findByRole('tab', { name: 'Bảng xếp hạng' })).toBeInTheDocument()
    expect(document.documentElement.lang).toBe('vi')
  })
  it('offers to try again when the server fails', async () => {
    server.use(
      http.get('*/api/contests', () =>
        HttpResponse.json({ error: { code: 'FORBIDDEN', message: '' } }, { status: 403 }),
      ),
    )
    renderApp('/contests', STUDENT)
    expect(await screen.findByRole('button', { name: 'Try again' })).toBeInTheDocument()
  })
})
