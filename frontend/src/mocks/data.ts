import type {
  Announcement,
  ContestDetail,
  Language,
  Level,
  RunDetail,
  Sample,
  SubmissionDetail,
  User,
} from '../api/types'

export const mockUsers: (User & { password: string; email?: string })[] = [
  { id: 1, username: 'admin', full_name: 'Administrator', role: 'admin', password: 'admin123' },
  { id: 2, username: 'student1', full_name: 'Nguyen Van A', role: 'student', password: '123456' },
]

const DAY = 86_400_000
const at = (offset: number) => new Date(Date.now() + offset).toISOString()

export type MockContest = Omit<ContestDetail, 'status' | 'server_time'>

export interface MockProblem {
  id: number
  contest_id: number
  code: string
  title: string
  title_vi: string
  level: Level
  max_points: number
  statement_md: string
  samples: Sample[]
  tags: string[]
}

export const PRACTICE_CONTEST = 9

/** Levels of the roadmap as lists of problem codes. */
export const MOCK_ROADMAP = [
  { title: 'First programs', title_vi: 'Những chương trình đầu tiên', codes: ['P_UPPER'] },
  { title: 'Next steps', title_vi: 'Những bước tiếp theo', codes: ['P_PRIME'] },
]

const problem = (
  id: number,
  contest_id: number,
  code: string,
  title: string,
  level: Level,
  samples: Sample[],
  tags: string[],
  title_vi = '',
): MockProblem => ({
  id,
  contest_id,
  code,
  title,
  title_vi,
  level,
  samples,
  tags,
  max_points: 100,
  statement_md: `${title}. Read the input and print the answer.\n\n### Input\n\nSee the sample.\n\n### Output\n\nThe answer.\n`,
})

export interface MockDb {
  contests: MockContest[]
  problems: MockProblem[]
  submissions: (SubmissionDetail & { user_id: number; polls: number })[]
  runs: (RunDetail & { polls: number })[]
  announcements: (Announcement & { contest_id: number })[]
}

const createDb = (): MockDb => ({
  contests: [
    {
      id: 1,
      code: 'C_BASIC',
      title: 'C Basic, week 1',
      description: 'Input, output and arithmetic.',
      start_time: at(-DAY),
      end_time: at(6 * DAY),
      show_leaderboard: true,
    },
    {
      id: 2,
      code: 'MIDTERM',
      title: 'Midterm',
      description: '',
      start_time: at(3 * DAY),
      end_time: at(3 * DAY + 5_400_000),
      show_leaderboard: false,
    },
  ],
  problems: [
    problem(
      1,
      1,
      'P_ADD',
      'Four operations',
      'easy',
      [{ input: '7 2\n', output: '9 5 14 3\n' }],
      ['math'],
    ),
    problem(
      2,
      1,
      'P_MAX',
      'Maximum of three',
      'easy',
      [{ input: '1 5 3\n', output: '5\n' }],
      ['conditions'],
    ),
    problem(
      3,
      1,
      'P_SUM',
      'Sum of an array',
      'medium',
      [{ input: '3\n1 2 3\n', output: '6\n' }],
      ['arrays'],
    ),
    problem(
      4,
      PRACTICE_CONTEST,
      'P_UPPER',
      'Uppercase text',
      'easy',
      [{ input: 'abc\n', output: 'ABC\n' }],
      ['strings'],
      'Đổi sang chữ hoa',
    ),
    problem(
      5,
      PRACTICE_CONTEST,
      'P_PRIME',
      'Prime number',
      'medium',
      [{ input: '7\n', output: 'YES\n' }],
      ['math'],
      'Số nguyên tố',
    ),
  ],
  submissions: [],
  runs: [],
  announcements: [
    {
      id: 1,
      contest_id: 1,
      title: 'Welcome',
      body_md: 'The contest is open for **one week**. Good luck!',
      created_at: at(-DAY),
    },
  ],
})

/** In-memory state: it starts over when the page reloads. */
export const db: MockDb = createDb()
export const resetDb = () => Object.assign(db, createDb())

export const MOCK_LANGUAGES: Language[] = ['cpp17', 'python3', 'c11', 'java17']
