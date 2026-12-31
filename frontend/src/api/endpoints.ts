import { api, apiFetch } from './client'
import type * as T from './types'

type Signal = AbortSignal | undefined

function fileForm(file: File, fields: Record<string, string | number | undefined> = {}) {
  const form = new FormData()
  form.set('file', file)
  for (const [key, value] of Object.entries(fields)) {
    if (value !== undefined) form.set(key, String(value))
  }
  return form
}

export interface PageQuery {
  page: number
  size: number
  search?: string
}

// --- auth and profile ---
export const login = (username: string, password: string) =>
  api<T.LoginResponse>('/auth/login', { method: 'POST', body: { username, password } })
export const register = (body: T.RegisterRequest) =>
  api<T.LoginResponse>('/auth/register', { method: 'POST', body })
export const getMe = (signal?: Signal) => api<T.User>('/auth/me', { signal })
export const changePassword = (old_password: string, new_password: string) =>
  api<void>('/auth/change-password', { method: 'POST', body: { old_password, new_password } })
export const getMyStats = (signal?: Signal) => api<T.UserStats>('/users/me/stats', { signal })

// --- contests ---
export const listContests = (query: PageQuery, signal?: Signal) =>
  api<T.Page<T.ContestListItem>>('/contests', { query: { ...query }, signal })
export const getContest = (id: number, signal?: Signal) =>
  api<T.ContestDetail>(`/contests/${id}`, { signal })
export const listProblems = (contestId: number, query: PageQuery, signal?: Signal) =>
  api<T.ProblemPage>(`/contests/${contestId}/problems`, { query: { ...query }, signal })
export const getProblem = (contestId: number, problemId: number, signal?: Signal) =>
  api<T.ProblemDetail>(`/contests/${contestId}/problems/${problemId}`, { signal })
export const getLeaderboard = (contestId: number, query: PageQuery, signal?: Signal) =>
  api<T.LeaderboardPage>(`/contests/${contestId}/leaderboard`, { query: { ...query }, signal })
export const listAnnouncements = (contestId: number, signal?: Signal) =>
  api<T.Announcement[]>(`/contests/${contestId}/announcements`, { signal })

export interface PracticeQuery extends PageQuery {
  tag?: string
  level?: string
}
export const listPractice = (query: PracticeQuery, signal?: Signal) =>
  api<T.PracticePage>('/practice/problems', { query: { ...query }, signal })
export const getRoadmap = (signal?: Signal) => api<T.Roadmap>('/roadmap', { signal })

// --- submissions and runs ---
export const submitCode = (
  contestId: number,
  problemId: number,
  body: { language: T.Language; source_code: string },
) =>
  api<{ submission_id: number }>(`/contests/${contestId}/problems/${problemId}/submit`, {
    method: 'POST',
    body,
  })
export const listSubmissions = (
  contestId: number,
  query: PageQuery & { problem_id?: number },
  signal?: Signal,
) =>
  api<T.Page<T.SubmissionListItem>>(`/contests/${contestId}/submissions`, {
    query: { ...query },
    signal,
  })
export interface HistoryQuery extends PageQuery {
  status?: string
  language?: string
}
export const listMySubmissions = (query: HistoryQuery, signal?: Signal) =>
  api<T.Page<T.MySubmission>>('/submissions', { query: { ...query }, signal })
export const getProblemStats = (contestId: number, problemId: number, signal?: Signal) =>
  api<T.ProblemStats>(`/contests/${contestId}/problems/${problemId}/stats`, { signal })
export const listProblemSubmissions = (
  contestId: number,
  problemId: number,
  query: PageQuery & { status?: string },
  signal?: Signal,
) =>
  api<T.Page<T.ProblemSubmission>>(`/contests/${contestId}/problems/${problemId}/submissions`, {
    query: { ...query },
    signal,
  })
export const getSubmission = (id: number, signal?: Signal) =>
  api<T.SubmissionDetail>(`/submissions/${id}`, { signal })
export const runCode = (
  contestId: number,
  problemId: number,
  body: { language: T.Language; source_code: string; input: string },
) =>
  api<{ run_id: number }>(`/contests/${contestId}/problems/${problemId}/run`, {
    method: 'POST',
    body,
  })
export const getRun = (id: number, signal?: Signal) => api<T.RunDetail>(`/runs/${id}`, { signal })

/** Follows a submission over Server-Sent Events. Resolves when the server ends the stream.
 *  (`EventSource` can't send the Authorization header, so the stream is read by hand.) */
export async function followSubmission(
  id: number,
  onStatus: (status: T.SubmissionStatus) => void,
  signal: AbortSignal,
): Promise<void> {
  const response = await apiFetch(`/submissions/${id}/events`, { signal })
  if (!response.body) return
  const reader = response.body.pipeThrough(new TextDecoderStream()).getReader()
  let buffer = ''
  for (;;) {
    const { done, value } = await reader.read()
    if (done) return
    buffer += value
    const events = buffer.split('\n\n')
    buffer = events.pop() ?? ''
    for (const event of events) {
      const data = event.split('\n').find((line) => line.startsWith('data: '))
      if (data) onStatus((JSON.parse(data.slice(6)) as { status: T.SubmissionStatus }).status)
    }
  }
}

// --- admin ---
const post = <R>(path: string, body?: unknown) => api<R>(path, { method: 'POST', body })
const patch = <R>(path: string, body: unknown) => api<R>(path, { method: 'PATCH', body })
const remove = (path: string) => api<void>(path, { method: 'DELETE' })

export const admin = {
  getContest: (id: number, signal?: Signal) =>
    api<T.AdminContest>(`/admin/contests/${id}`, { signal }),
  createContest: (body: Omit<T.AdminContest, 'id'>) =>
    post<T.AdminContest>('/admin/contests', body),
  updateContest: (id: number, body: Partial<Omit<T.AdminContest, 'id' | 'code'>>) =>
    patch<T.AdminContest>(`/admin/contests/${id}`, body),
  exportScores: async (id: number) => (await apiFetch(`/admin/contests/${id}/export.csv`)).blob(),

  listContestProblems: (id: number, signal?: Signal) =>
    api<T.AdminContestProblem[]>(`/admin/contests/${id}/problems`, { signal }),
  attachProblem: (
    id: number,
    body: { problem_id: number; max_points: number; order_index: number },
  ) => post<void>(`/admin/contests/${id}/problems`, body),
  updateContestProblem: (
    id: number,
    problemId: number,
    body: { max_points?: number; order_index?: number },
  ) => patch<void>(`/admin/contests/${id}/problems/${problemId}`, body),
  detachProblem: (id: number, problemId: number) =>
    remove(`/admin/contests/${id}/problems/${problemId}`),

  listContestSubmissions: (
    id: number,
    query: PageQuery & { problem_id?: number; status?: string },
    signal?: Signal,
  ) =>
    api<T.Page<T.AdminSubmission>>(`/admin/contests/${id}/submissions`, {
      query: { ...query },
      signal,
    }),
  listParticipants: (id: number, query: PageQuery, signal?: Signal) =>
    api<T.Page<T.AdminUser>>(`/admin/contests/${id}/participants`, {
      query: { page: query.page, size: query.size },
      signal,
    }),
  addParticipants: (id: number, user_ids: number[]) =>
    post<{ added: number }>(`/admin/contests/${id}/participants`, { user_ids }),
  removeParticipant: (id: number, userId: number) =>
    remove(`/admin/contests/${id}/participants/${userId}`),
  createAnnouncement: (id: number, body: { title: string; body_md: string }) =>
    post<T.Announcement>(`/admin/contests/${id}/announcements`, body),
  deleteAnnouncement: (id: number) => remove(`/admin/announcements/${id}`),

  listProblems: (query: PageQuery, signal?: Signal) =>
    api<T.Page<T.AdminProblemListItem>>('/admin/problems', { query: { ...query }, signal }),
  getProblem: (id: number, signal?: Signal) =>
    api<T.AdminProblem>(`/admin/problems/${id}`, { signal }),
  createProblem: (body: Omit<T.AdminProblem, 'id'>) =>
    post<T.AdminProblem>('/admin/problems', body),
  updateProblem: (id: number, body: Partial<Omit<T.AdminProblem, 'id' | 'code'>>) =>
    patch<T.AdminProblem>(`/admin/problems/${id}`, body),
  uploadTestcases: (id: number, file: File, sample_count: number) =>
    post<{ testcase_count: number }>(
      `/admin/problems/${id}/testcases`,
      fileForm(file, { sample_count }),
    ),
  uploadChecker: (id: number, file: File) =>
    post<{ size_bytes: number }>(`/admin/problems/${id}/checker`, fileForm(file)),

  rejudgeSubmission: (id: number) => post<{ count: number }>(`/admin/submissions/${id}/rejudge`),
  rejudgeProblem: (contestId: number, problemId: number) =>
    post<{ count: number }>(`/admin/contests/${contestId}/problems/${problemId}/rejudge`),
  startPlagiarism: (contestId: number, problemId: number) =>
    post<{ job_id: number }>(`/admin/contests/${contestId}/problems/${problemId}/plagiarism`),
  getPlagiarism: (jobId: number, signal?: Signal) =>
    api<T.PlagiarismReport>(`/admin/plagiarism/${jobId}`, { signal }),

  listUsers: (query: PageQuery, signal?: Signal) =>
    api<T.Page<T.AdminUser>>('/admin/users', { query: { ...query }, signal }),
  importUsers: (file: File, contest_id?: number) =>
    post<T.ImportResult>('/admin/users/import', fileForm(file, { contest_id })),
}
