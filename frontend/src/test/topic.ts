import type { RoadmapProblem } from '../api/types'

/** Problems 1, 2, 3, … of a topic; an `x` in the pattern stands for a solved one. */
export const topicProblems = (pattern: string): RoadmapProblem[] =>
  [...pattern].map((mark, i) => ({
    id: i + 1,
    code: `P${i + 1}`,
    title: `Problem ${i + 1}`,
    title_vi: `Bài ${i + 1}`,
    level: 'easy',
    max_points: 100,
    points_earned: mark === 'x' ? 100 : 0,
    is_complete: mark === 'x',
  }))
