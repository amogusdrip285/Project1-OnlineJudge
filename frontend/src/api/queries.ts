import {
  keepPreviousData,
  queryOptions,
  useQuery,
  useQueryClient,
  type QueryClient,
} from '@tanstack/react-query'
import { useEffect, useState } from 'react'

import * as endpoints from './endpoints'
import type { SubmissionDetail, SubmissionStatus } from './types'

const POLL_MS = 1500
const ANNOUNCEMENT_POLL_MS = 60_000
const LEADERBOARD_POLL_MS = 30_000
const RESULTS_POLL_MS = 15_000

export const isJudging = (status: SubmissionStatus) => status === 'PENDING' || status === 'JUDGING'

export const contestQuery = (id: number) =>
  queryOptions({
    queryKey: ['contest', id],
    queryFn: ({ signal }) => endpoints.getContest(id, signal),
  })

export const contestsQuery = (query: endpoints.PageQuery) =>
  queryOptions({
    queryKey: ['contests', query],
    queryFn: ({ signal }) => endpoints.listContests(query, signal),
    placeholderData: keepPreviousData,
  })

export const problemsQuery = (contestId: number, query: endpoints.PageQuery) =>
  queryOptions({
    queryKey: ['contest', contestId, 'problems', query],
    queryFn: ({ signal }) => endpoints.listProblems(contestId, query, signal),
    placeholderData: keepPreviousData,
  })

/** Everything the balloon rack shows. 100 is the largest page the API allows. */
export const rackQuery = (contestId: number) => problemsQuery(contestId, { page: 1, size: 100 })

export const problemQuery = (contestId: number, problemId: number) =>
  queryOptions({
    queryKey: ['contest', contestId, 'problem', problemId],
    queryFn: ({ signal }) => endpoints.getProblem(contestId, problemId, signal),
  })

export const submissionsQuery = (
  contestId: number,
  query: endpoints.PageQuery & { problem_id?: number },
) =>
  queryOptions({
    queryKey: ['contest', contestId, 'submissions', query],
    queryFn: ({ signal }) => endpoints.listSubmissions(contestId, query, signal),
    placeholderData: keepPreviousData,
    refetchInterval: ({ state }) =>
      state.data?.items.some((item) => isJudging(item.status)) ? POLL_MS : false,
  })

/** The user's own submissions everywhere. */
export const historyQuery = (query: endpoints.HistoryQuery) =>
  queryOptions({
    queryKey: ['history', query],
    queryFn: ({ signal }) => endpoints.listMySubmissions(query, signal),
    placeholderData: keepPreviousData,
    refetchInterval: ({ state }) =>
      state.data?.items.some((item) => isJudging(item.status)) ? POLL_MS : false,
  })

export const problemStatsQuery = (contestId: number, problemId: number) =>
  queryOptions({
    queryKey: ['contest', contestId, 'problem', problemId, 'stats'],
    queryFn: ({ signal }) => endpoints.getProblemStats(contestId, problemId, signal),
    refetchInterval: RESULTS_POLL_MS,
  })

export const problemSubmissionsQuery = (
  contestId: number,
  problemId: number,
  query: endpoints.PageQuery & { status?: string },
) =>
  queryOptions({
    queryKey: ['contest', contestId, 'problem', problemId, 'submissions', query],
    queryFn: ({ signal }) => endpoints.listProblemSubmissions(contestId, problemId, query, signal),
    placeholderData: keepPreviousData,
    refetchInterval: ({ state }) =>
      state.data?.items.some((item) => isJudging(item.status)) ? POLL_MS : RESULTS_POLL_MS,
  })

export const leaderboardQuery = (contestId: number, query: endpoints.PageQuery) =>
  queryOptions({
    queryKey: ['contest', contestId, 'leaderboard', query],
    queryFn: ({ signal }) => endpoints.getLeaderboard(contestId, query, signal),
    placeholderData: keepPreviousData,
    refetchInterval: LEADERBOARD_POLL_MS,
  })

export const announcementsQuery = (contestId: number) =>
  queryOptions({
    queryKey: ['contest', contestId, 'announcements'],
    queryFn: ({ signal }) => endpoints.listAnnouncements(contestId, signal),
    refetchInterval: ANNOUNCEMENT_POLL_MS,
  })

export const practiceQuery = (query: endpoints.PracticeQuery) =>
  queryOptions({
    queryKey: ['practice', query],
    queryFn: ({ signal }) => endpoints.listPractice(query, signal),
    placeholderData: keepPreviousData,
  })

export const roadmapQuery = queryOptions({
  queryKey: ['roadmap'],
  queryFn: ({ signal }) => endpoints.getRoadmap(signal),
})

export const statsQuery = queryOptions({
  queryKey: ['stats'],
  queryFn: ({ signal }) => endpoints.getMyStats(signal),
})

const submissionKey = (id: number) => ['submission', id] as const

/** Scores changed: refresh every view that shows them. */
export function refreshScores(client: QueryClient, contestId: number) {
  void client.invalidateQueries({ queryKey: ['contest', contestId] })
  void client.invalidateQueries({ queryKey: ['practice'] })
  void client.invalidateQueries({ queryKey: ['roadmap'] })
  void client.invalidateQueries({ queryKey: ['stats'] })
  void client.invalidateQueries({ queryKey: ['history'] })
}

/** A submission that updates itself until it is judged: live events, or polling without them. */
export function useSubmission(id: number | null) {
  const client = useQueryClient()
  const [liveId, setLiveId] = useState<number | null>(null)
  const query = useQuery({
    queryKey: submissionKey(id ?? 0),
    queryFn: ({ signal }) => endpoints.getSubmission(id!, signal),
    enabled: id !== null,
    refetchInterval: ({ state }) =>
      state.data && isJudging(state.data.status) && liveId !== id ? POLL_MS : false,
  })
  const waiting = query.data ? isJudging(query.data.status) : false
  const contestId = query.data?.contest_id

  useEffect(() => {
    if (id === null || !waiting || contestId === undefined) return
    const controller = new AbortController()
    let finished = false
    endpoints
      .followSubmission(
        id,
        (status) => {
          setLiveId(id)
          if (isJudging(status)) {
            client.setQueryData<SubmissionDetail>(submissionKey(id), (old) =>
              old ? { ...old, status } : old,
            )
          } else {
            finished = true
            void client.invalidateQueries({ queryKey: submissionKey(id) })
          }
        },
        controller.signal,
      )
      .catch(() => {})
      .finally(() => {
        if (!controller.signal.aborted && !finished) setLiveId(null) // back to polling
      })
    return () => {
      controller.abort()
      setLiveId(null)
      // Runs when judging ends (or the page is left): scores may be different now.
      refreshScores(client, contestId)
    }
  }, [client, id, waiting, contestId])

  return query
}

export function useRun(id: number | null) {
  return useQuery({
    queryKey: ['run', id],
    queryFn: ({ signal }) => endpoints.getRun(id!, signal),
    enabled: id !== null,
    refetchInterval: ({ state }) =>
      !state.data || state.data.status === 'PENDING' || state.data.status === 'JUDGING'
        ? 500
        : false,
  })
}
