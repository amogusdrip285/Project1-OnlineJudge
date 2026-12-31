import { http, HttpResponse } from 'msw'

import type {
  ContestDetail,
  Language,
  ProblemStats,
  RegisterRequest,
  SubmissionListItem,
  UserStats,
} from '../api/types'
import {
  db,
  MOCK_LANGUAGES,
  MOCK_ROADMAP,
  mockUsers,
  PRACTICE_CONTEST,
  type MockContest,
  type MockProblem,
} from './data'

// Student API with the exact shapes of docs/MASTER_PLAN.md §6.2. Every solution is accepted: the
// verdicts themselves need the real judge. Admin pages need the real backend as well.

/** The hidden contest that holds the practice problems; it is never listed. */
const PRACTICE: MockContest = {
  id: PRACTICE_CONTEST,
  code: 'practice',
  title: 'Practice',
  description: '',
  start_time: null,
  end_time: null,
  show_leaderboard: false,
}
const TESTS = 10
/** The mock contest without a leaderboard. */
const HIDDEN_RESULTS_CONTEST = 2
const TOKEN_PREFIX = 'mock-'

const fail = (status: number, code: string, message: string) =>
  HttpResponse.json({ error: { code, message } }, { status })
const notFound = () => fail(404, 'NOT_FOUND', 'Not found')

function userOf(request: Request) {
  const token = request.headers.get('Authorization')?.replace(`Bearer ${TOKEN_PREFIX}`, '')
  const found = mockUsers.find((user) => String(user.id) === token)
  if (!found) return null
  const { password: _password, ...user } = found
  return user
}

const signedIn =
  (
    handle: (context: {
      user: NonNullable<ReturnType<typeof userOf>>
      request: Request
      url: URL
      id: (name: string) => number
    }) => Response | Promise<Response>,
  ) =>
  ({
    request,
    params,
  }: {
    request: Request
    params: Record<string, string | readonly string[] | undefined>
  }) => {
    const user = userOf(request)
    if (!user) return fail(401, 'UNAUTHORIZED', 'Not authenticated')
    return handle({ user, request, url: new URL(request.url), id: (name) => Number(params[name]) })
  }

function paginate<T>(items: T[], url: URL) {
  const page = Number(url.searchParams.get('page') ?? 1)
  const size = Number(url.searchParams.get('size') ?? 5)
  return { items: items.slice((page - 1) * size, page * size), page, size, total: items.length }
}

const matches = (url: URL, ...texts: string[]) => {
  const search = (url.searchParams.get('search') ?? '').toLowerCase()
  return texts.some((text) => text.toLowerCase().includes(search))
}

function withStatus(contest: MockContest): ContestDetail {
  const now = Date.now()
  const status =
    contest.start_time && Date.parse(contest.start_time) > now
      ? 'upcoming'
      : contest.end_time && Date.parse(contest.end_time) < now
        ? 'ended'
        : 'running'
  return { ...contest, status, server_time: new Date(now).toISOString() }
}

function progress(problem: MockProblem, userId: number) {
  const accepted = db.submissions.filter(
    (item) => item.problem_id === problem.id && item.status === 'AC',
  )
  const mine = accepted.some((item) => item.user_id === userId)
  return {
    points_earned: mine ? problem.max_points : 0,
    is_complete: mine,
    solved_count: new Set(accepted.map((item) => item.user_id)).size,
    attempted_count: new Set(
      db.submissions.filter((item) => item.problem_id === problem.id).map((item) => item.user_id),
    ).size,
  }
}

const listFields = ({ id, code, title, title_vi, level, max_points }: MockProblem) => ({
  id,
  code,
  title,
  title_vi,
  level,
  max_points,
})

const problemsOf = (contestId: number) =>
  db.problems.filter((problem) => problem.contest_id === contestId)

/** PENDING → JUDGING → AC over three polls. */
function advance(submission: (typeof db.submissions)[number]) {
  submission.polls++
  if (submission.polls === 2) submission.status = 'JUDGING'
  if (submission.polls < 3 || submission.status === 'AC') return
  Object.assign(submission, {
    status: 'AC',
    score: submission.max_points,
    tests_passed: TESTS,
    tests_total: TESTS,
    time_ms: 12,
    memory_kb: 3400,
    judged_at: new Date().toISOString(),
    results: Array.from({ length: TESTS }, (_, index) => ({
      order_index: index + 1,
      verdict: 'AC' as const,
      time_ms: 10 + (index % 3),
      memory_kb: 3400,
      is_sample: index === 0,
      sample: null,
    })),
  })
}

export const handlers = [
  http.post('*/api/auth/login', async ({ request }) => {
    const body = (await request.json()) as { username: string; password: string }
    const user = mockUsers.find(
      (item) => item.username === body.username && item.password === body.password,
    )
    if (!user) return fail(401, 'UNAUTHORIZED', 'Wrong username or password')
    const { password: _password, email: _email, ...profile } = user
    return HttpResponse.json({ token: `${TOKEN_PREFIX}${user.id}`, user: profile })
  }),
  http.post('*/api/auth/register', async ({ request }) => {
    const body = (await request.json()) as RegisterRequest
    const taken = (key: 'username' | 'email') =>
      mockUsers.some((item) => item[key]?.toLowerCase() === body[key].toLowerCase())
    if (taken('username')) return fail(409, 'USERNAME_TAKEN', 'This username is taken')
    if (taken('email')) return fail(409, 'EMAIL_TAKEN', 'This email already has an account')
    const user = { ...body, id: mockUsers.length + 1, role: 'student' as const }
    mockUsers.push(user)
    const { password: _password, email: _email, ...profile } = user
    return HttpResponse.json({ token: `${TOKEN_PREFIX}${user.id}`, user: profile }, { status: 201 })
  }),
  http.get(
    '*/api/auth/me',
    signedIn(({ user }) => HttpResponse.json(user)),
  ),
  http.post(
    '*/api/auth/change-password',
    signedIn(() => new HttpResponse(null, { status: 204 })),
  ),

  http.get(
    '*/api/users/me/stats',
    signedIn(({ user }) => {
      const mine = db.submissions.filter((item) => item.user_id === user.id)
      const stats: UserStats = {
        solved_count: db.problems.filter((item) => progress(item, user.id).is_complete).length,
        submission_count: mine.length,
        by_verdict: {},
        by_language: {},
        activity: [],
      }
      for (const { status, language } of mine) {
        stats.by_verdict[status] = (stats.by_verdict[status] ?? 0) + 1
        stats.by_language[language] = (stats.by_language[language] ?? 0) + 1
      }
      if (mine.length > 0) {
        const date = new Date().toISOString().slice(0, 10)
        stats.activity.push({ date, count: mine.length })
      }
      return HttpResponse.json(stats)
    }),
  ),

  http.get(
    '*/api/contests',
    signedIn(({ url }) => {
      const found = db.contests.filter((item) => matches(url, item.title, item.code))
      return HttpResponse.json(
        paginate(
          found.map((contest) => {
            const { description: _d, show_leaderboard: _s, ...item } = withStatus(contest)
            return { ...item, problem_count: problemsOf(contest.id).length }
          }),
          url,
        ),
      )
    }),
  ),
  http.get(
    '*/api/contests/:contest',
    signedIn(({ id }) => {
      const contest = [...db.contests, PRACTICE].find((item) => item.id === id('contest'))
      return contest ? HttpResponse.json(withStatus(contest)) : notFound()
    }),
  ),
  http.get(
    '*/api/contests/:contest/announcements',
    signedIn(({ id }) =>
      HttpResponse.json(
        db.announcements
          .filter((item) => item.contest_id === id('contest'))
          .map(({ id: announcementId, title, body_md, created_at }) => ({
            id: announcementId,
            title,
            body_md,
            created_at,
          })),
      ),
    ),
  ),
  http.get(
    '*/api/contests/:contest/problems',
    signedIn(({ id, url, user }) => {
      const contest = db.contests.find((item) => item.id === id('contest'))
      if (!contest) return notFound()
      if (withStatus(contest).status === 'upcoming') {
        return fail(403, 'CONTEST_NOT_STARTED', 'The contest has not started yet')
      }
      const all = problemsOf(contest.id).map((item, index) => ({
        ...listFields(item),
        position: index + 1,
        ...progress(item, user.id),
      }))
      return HttpResponse.json({
        ...paginate(
          all.filter((item) => matches(url, item.title, item.code)),
          url,
        ),
        total_points_earned: all.reduce((sum, item) => sum + item.points_earned, 0),
        total_max_points: all.reduce((sum, item) => sum + item.max_points, 0),
      })
    }),
  ),
  http.get(
    '*/api/contests/:contest/problems/:problem',
    signedIn(({ id, user }) => {
      const list = problemsOf(id('contest'))
      const index = list.findIndex((item) => item.id === id('problem'))
      if (index < 0) return notFound()
      const { statement_md, samples } = list[index]
      return HttpResponse.json({
        ...listFields(list[index]),
        position: index + 1,
        statement_md,
        statement_vi_md: '',
        samples,
        time_limit_ms: 1000,
        memory_limit_mb: 256,
        points_earned: progress(list[index], user.id).points_earned,
        languages: MOCK_LANGUAGES,
        checker_type: 'exact',
        float_epsilon: 0.000001,
      })
    }),
  ),
  http.get(
    '*/api/contests/:contest/leaderboard',
    signedIn(({ id, url }) => {
      const problems = problemsOf(id('contest'))
      const rows = mockUsers
        .filter((user) => db.submissions.some((item) => item.user_id === user.id))
        .map(({ id: userId, username, full_name }) => {
          const cells = problems.map((problem) => ({
            problem_id: problem.id,
            score: progress(problem, userId).points_earned,
            attempts: db.submissions.filter(
              (item) => item.user_id === userId && item.problem_id === problem.id,
            ).length,
          }))
          return {
            user: { id: userId, username, full_name },
            total_score: cells.reduce((sum, cell) => sum + cell.score, 0),
            solved_count: cells.filter((cell) => cell.score > 0).length,
            last_improvement_at: new Date().toISOString(),
            cells,
          }
        })
        .sort((a, b) => b.total_score - a.total_score)
        .map((row, index) => ({ rank: index + 1, ...row }))
      return HttpResponse.json({
        problems: problems.map(({ id: problem_id, code, max_points }) => ({
          problem_id,
          code,
          max_points,
        })),
        ...paginate(rows, url),
      })
    }),
  ),

  http.get(
    '*/api/practice/problems',
    signedIn(({ url, user }) => {
      const tag = url.searchParams.get('tag')
      const level = url.searchParams.get('level')
      const practice = db.problems.filter((item) => item.contest_id === 9)
      const found = practice.filter(
        (item) =>
          matches(url, item.title, item.code) &&
          (!tag || item.tags.includes(tag)) &&
          (!level || item.level === level),
      )
      return HttpResponse.json({
        ...paginate(
          found.map((item) => ({
            ...listFields(item),
            contest_id: item.contest_id,
            tags: item.tags,
            ...progress(item, user.id),
          })),
          url,
        ),
        tags: [...new Set(practice.flatMap((item) => item.tags))].sort(),
      })
    }),
  ),

  http.get(
    '*/api/roadmap',
    signedIn(({ user }) => {
      const text = { description: 'About this part.', description_vi: 'Về phần này.' }
      return HttpResponse.json({
        contest_id: PRACTICE_CONTEST,
        levels: MOCK_ROADMAP.map(({ codes, title, title_vi }, position) => {
          const heading = { title, title_vi }
          const problems = db.problems
            .filter((item) => codes.includes(item.code))
            .map((item) => {
              const { points_earned, is_complete } = progress(item, user.id)
              return { ...listFields(item), points_earned, is_complete }
            })
          const topic = { slug: `topic-${position}`, ...heading, ...text, problems }
          return { position, ...heading, ...text, groups: [{ ...heading, topics: [topic] }] }
        }),
      })
    }),
  ),

  http.post(
    '*/api/contests/:contest/problems/:problem/submit',
    signedIn(async ({ request, id, user }) => {
      const problem = problemsOf(id('contest')).find((item) => item.id === id('problem'))
      if (!problem) return notFound()
      const body = (await request.json()) as { language: Language; source_code: string }
      const submission_id = db.submissions.length + 1
      db.submissions.unshift({
        id: submission_id,
        user_id: user.id,
        polls: 0,
        contest_id: problem.contest_id,
        problem_id: problem.id,
        problem_title: problem.title,
        problem_title_vi: problem.title_vi,
        language: body.language,
        source_code: body.source_code,
        status: 'PENDING',
        score: 0,
        max_points: problem.max_points,
        tests_passed: 0,
        tests_total: 0,
        time_ms: null,
        memory_kb: null,
        compile_output: null,
        username: user.username,
        full_name: user.full_name,
        created_at: new Date().toISOString(),
        judged_at: null,
        results: [],
      })
      return HttpResponse.json({ submission_id }, { status: 201 })
    }),
  ),
  http.get(
    '*/api/contests/:contest/submissions',
    signedIn(({ id, url, user }) => {
      const problem = url.searchParams.get('problem_id')
      const found = db.submissions.filter(
        (item) =>
          item.user_id === user.id &&
          item.contest_id === id('contest') &&
          (!problem || item.problem_id === Number(problem)),
      )
      const items = found.map((item): SubmissionListItem => ({
        id: item.id,
        problem_id: item.problem_id,
        problem_title: item.problem_title,
        problem_title_vi: item.problem_title_vi,
        language: item.language,
        status: item.status,
        score: item.score,
        max_points: item.max_points,
        tests_passed: item.tests_passed,
        tests_total: item.tests_total,
        time_ms: item.time_ms,
        memory_kb: item.memory_kb,
        created_at: item.created_at,
      }))
      return HttpResponse.json(paginate(items, url))
    }),
  ),
  http.get(
    '*/api/submissions',
    signedIn(({ url, user }) => {
      const [status, language] = ['status', 'language'].map((name) => url.searchParams.get(name))
      const found = db.submissions.filter(
        (item) =>
          item.user_id === user.id &&
          (!status || item.status === status) &&
          (!language || item.language === language) &&
          matches(url, item.problem_title, item.problem_title_vi),
      )
      const items = found.map((item) => {
        const contest = [...db.contests, PRACTICE].find(({ id }) => id === item.contest_id)
        return { ...item, contest_code: contest?.code, contest_title: contest?.title }
      })
      return HttpResponse.json(paginate(items, url))
    }),
  ),
  http.get(
    '*/api/contests/:contest/problems/:problem/submissions',
    signedIn(({ id, url, user }) => {
      const status = url.searchParams.get('status')
      const found = db.submissions
        .filter((item) => item.problem_id === id('problem') && (!status || item.status === status))
        .map((item) => ({ ...item, can_open: item.user_id === user.id || user.role === 'admin' }))
      return HttpResponse.json(paginate(found, url))
    }),
  ),
  http.get(
    '*/api/contests/:contest/problems/:problem/stats',
    signedIn(({ id }) => {
      if (id('contest') === HIDDEN_RESULTS_CONTEST) {
        return fail(403, 'LEADERBOARD_HIDDEN', 'The results of this contest are hidden')
      }
      const found = db.submissions.filter((item) => item.problem_id === id('problem'))
      const by_verdict: ProblemStats['by_verdict'] = {}
      for (const { status } of found) by_verdict[status] = (by_verdict[status] ?? 0) + 1
      const people = (items: typeof found) => new Set(items.map((item) => item.user_id)).size
      const accepted = found.filter((item) => item.status === 'AC')
      const stats: ProblemStats = {
        submission_count: found.length,
        attempted_count: people(found),
        solved_count: people(accepted),
        by_verdict,
        fastest: accepted.slice(0, 1).map((item) => ({ ...item, time_ms: item.time_ms ?? 0 })),
      }
      return HttpResponse.json(stats)
    }),
  ),
  // No live events here, so the page falls back to polling.
  http.get('*/api/submissions/:submission/events', () => notFound()),
  http.get(
    '*/api/submissions/:submission',
    signedIn(({ id, user }) => {
      const submission = db.submissions.find(
        (item) => item.id === id('submission') && item.user_id === user.id,
      )
      if (!submission) return notFound()
      advance(submission)
      const { user_id: _user, polls: _polls, ...detail } = submission
      return HttpResponse.json(detail)
    }),
  ),
  http.post(
    '*/api/contests/:contest/problems/:problem/run',
    signedIn(({ id }) => {
      const problem = problemsOf(id('contest')).find((item) => item.id === id('problem'))
      if (!problem) return notFound()
      const run_id = db.runs.length + 1
      db.runs.push({
        id: run_id,
        polls: 0,
        status: 'PENDING',
        verdict: null,
        stdout: problem.samples[0].output,
        stderr: '',
        compile_output: null,
        time_ms: 3,
        memory_kb: 3300,
        created_at: new Date().toISOString(),
      })
      return HttpResponse.json({ run_id }, { status: 201 })
    }),
  ),
  http.get(
    '*/api/runs/:run',
    signedIn(({ id }) => {
      const run = db.runs.find((item) => item.id === id('run'))
      if (!run) return notFound()
      if (++run.polls >= 2) Object.assign(run, { status: 'DONE', verdict: 'OK' })
      const { polls: _polls, ...detail } = run
      return HttpResponse.json(detail)
    }),
  ),
]
