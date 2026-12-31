import type { RoadmapLevel, RoadmapProblem, RoadmapTopic } from '../api/types'

/** Code of the hidden contest that holds the practice problems. */
export const PRACTICE_CODE = 'practice'

/** Router state of links from the roadmap: the problem page then steps through the roadmap. */
export const FROM_ROADMAP = { from: 'roadmap' } as const

export const isFromRoadmap = (state: unknown) =>
  (state as { from?: unknown } | null)?.from === FROM_ROADMAP.from

export const topicsOf = (level: RoadmapLevel): RoadmapTopic[] =>
  level.groups.flatMap((group) => group.topics)

export const problemsOf = (levels: RoadmapLevel[]) =>
  levels.flatMap(topicsOf).flatMap((topic) => topic.problems)

export function countSolved(problems: { is_complete: boolean }[]) {
  return {
    solved: problems.filter((problem) => problem.is_complete).length,
    total: problems.length,
  }
}

/** The first level with an unsolved problem. */
export const currentLevel = (levels: RoadmapLevel[]) =>
  levels.find((level) => problemsOf([level]).some((problem) => !problem.is_complete))

/** Problems of a topic before "show more" is pressed, and the fewest before solved ones join in. */
const PREVIEW = 4
const FEWEST_UNSOLVED = 3

/** What a closed topic shows: the next unsolved problems. With fewer than three of those left,
 *  solved ones fill the rest. */
export function previewOf(problems: RoadmapProblem[]): RoadmapProblem[] {
  const unsolved = problems.filter((problem) => !problem.is_complete)
  if (unsolved.length >= FEWEST_UNSOLVED) return unsolved.slice(0, PREVIEW)
  const solved = problems.filter((problem) => problem.is_complete)
  return [...unsolved, ...solved].slice(0, PREVIEW)
}
