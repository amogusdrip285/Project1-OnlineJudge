// Field names match docs/MASTER_PLAN.md §6.2 and docs/FEATURES.md exactly (snake_case).

export type Role = 'student' | 'admin'
export type Level = 'easy' | 'medium' | 'hard'
export type Language = 'cpp17' | 'python3' | 'c11' | 'java17'
export type ContestStatus = 'upcoming' | 'running' | 'ended'
export type TestVerdict = 'AC' | 'WA' | 'TLE' | 'MLE' | 'RE'
export type SubmissionStatus = 'PENDING' | 'JUDGING' | TestVerdict | 'CE' | 'PARTIAL' | 'SE'
export type CheckerType = 'exact' | 'float' | 'custom'

export interface Page<T> {
  items: T[]
  page: number
  size: number
  total: number
}

export interface User {
  id: number
  username: string
  full_name: string
  role: Role
}

export interface RegisterRequest {
  username: string
  full_name: string
  email: string
  password: string
}

export interface LoginResponse {
  token: string
  user: User
}

export interface ContestListItem {
  id: number
  code: string
  title: string
  start_time: string | null
  end_time: string | null
  problem_count: number
  status: ContestStatus
  server_time: string
}

export interface ContestDetail extends Omit<ContestListItem, 'problem_count'> {
  description: string
  show_leaderboard: boolean
}

export interface ProblemListItem {
  id: number
  position: number
  code: string
  title: string
  title_vi: string
  level: Level
  max_points: number
  points_earned: number
  is_complete: boolean
  solved_count: number
  attempted_count: number
}

export interface ProblemPage extends Page<ProblemListItem> {
  total_points_earned: number
  total_max_points: number
}

export interface Sample {
  input: string
  output: string
}

export interface ProblemDetail {
  id: number
  position: number
  code: string
  title: string
  title_vi: string
  statement_md: string
  statement_vi_md: string
  level: Level
  time_limit_ms: number
  memory_limit_mb: number
  max_points: number
  points_earned: number
  samples: Sample[]
  languages: Language[]
  checker_type: CheckerType
  float_epsilon: number
}

export interface PracticeProblem extends Omit<ProblemListItem, 'position'> {
  contest_id: number
  tags: string[]
}

export interface PracticePage extends Page<PracticeProblem> {
  tags: string[]
}

export interface RoadmapProblem {
  id: number
  code: string
  title: string
  title_vi: string
  level: Level
  max_points: number
  points_earned: number
  is_complete: boolean
}

interface RoadmapHeading {
  title: string
  title_vi: string
}

export interface RoadmapTopic extends RoadmapHeading {
  slug: string
  description: string
  description_vi: string
  problems: RoadmapProblem[]
}

export interface RoadmapLevel extends RoadmapHeading {
  position: number
  description: string
  description_vi: string
  groups: (RoadmapHeading & { topics: RoadmapTopic[] })[]
}

export interface Roadmap {
  contest_id: number | null
  levels: RoadmapLevel[]
}

export interface SubmissionListItem {
  id: number
  problem_id: number
  problem_title: string
  problem_title_vi: string
  language: Language
  status: SubmissionStatus
  score: number
  max_points: number
  tests_passed: number
  tests_total: number
  time_ms: number | null
  memory_kb: number | null
  created_at: string
}

export interface MySubmission extends SubmissionListItem {
  contest_id: number
  contest_code: string
  contest_title: string
}

/** One row of a problem's public results: no source code. */
export interface ProblemSubmission {
  id: number
  username: string
  full_name: string
  language: Language
  status: SubmissionStatus
  score: number
  max_points: number
  tests_passed: number
  tests_total: number
  time_ms: number | null
  memory_kb: number | null
  created_at: string
  can_open: boolean
}

export interface ProblemStats {
  submission_count: number
  solved_count: number
  attempted_count: number
  by_verdict: Partial<Record<SubmissionStatus, number>>
  fastest: {
    username: string
    full_name: string
    language: Language
    time_ms: number
    memory_kb: number | null
  }[]
}

export interface TestResult {
  order_index: number
  verdict: TestVerdict
  time_ms: number
  memory_kb: number
  is_sample: boolean
  sample: { input: string | null; expected: string | null; output: string | null } | null
}

export interface SubmissionDetail extends SubmissionListItem {
  contest_id: number
  source_code: string
  compile_output: string | null
  username: string
  full_name: string
  judged_at: string | null
  results: TestResult[]
}

export interface RunDetail {
  id: number
  status: 'PENDING' | 'JUDGING' | 'DONE' | 'CE' | 'SE'
  verdict: 'OK' | 'TLE' | 'MLE' | 'RE' | null
  stdout: string | null
  stderr: string | null
  compile_output: string | null
  time_ms: number | null
  memory_kb: number | null
  created_at: string
}

export interface LeaderboardRow {
  rank: number
  user: { id: number; username: string; full_name: string }
  total_score: number
  solved_count: number
  last_improvement_at: string | null
  cells: { problem_id: number; score: number; attempts: number }[]
}

export interface LeaderboardPage extends Page<LeaderboardRow> {
  problems: { problem_id: number; code: string; max_points: number }[]
}

export interface Announcement {
  id: number
  title: string
  body_md: string
  created_at: string
}

export interface UserStats {
  solved_count: number
  submission_count: number
  by_verdict: Partial<Record<SubmissionStatus, number>>
  by_language: Partial<Record<Language, number>>
  activity: { date: string; count: number }[]
}

// --- admin ---

export interface AdminContest {
  id: number
  code: string
  title: string
  description: string
  start_time: string | null
  end_time: string | null
  is_public: boolean
  show_leaderboard: boolean
}

export interface AdminProblem {
  id: number
  code: string
  title: string
  title_vi: string
  statement_md: string
  statement_vi_md: string
  level: Level
  time_limit_ms: number
  memory_limit_mb: number
  checker_type: CheckerType
  float_epsilon: number
  tags: string[]
  is_practice: boolean
}

export interface AdminProblemListItem {
  id: number
  code: string
  title: string
  title_vi: string
  level: Level
  is_practice: boolean
  tags: string[]
  testcase_count: number
  contest_count: number
}

export interface AdminContestProblem {
  problem_id: number
  code: string
  title: string
  title_vi: string
  level: Level
  max_points: number
  order_index: number
  testcase_count: number
  submission_count: number
}

export interface AdminSubmission extends SubmissionListItem {
  username: string
  full_name: string
}

export interface AdminUser extends User {
  /** null for accounts that a teacher made. */
  email: string | null
  created_at: string
}

export interface ImportResult {
  created: number
  existing: number
  added_to_contest: number
  errors: { line: number; reason: string }[]
}

export interface PlagiarismReport {
  id: number
  status: 'PENDING' | 'RUNNING' | 'DONE' | 'FAILED'
  error: string | null
  finished_at: string | null
  pairs: {
    similarity: number
    a: { submission_id: number; username: string }
    b: { submission_id: number; username: string }
  }[]
}
