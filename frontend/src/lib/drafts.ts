import type { Language } from '../api/types'

/** F15 drafts. The key holds the user id too: lab computers are shared, and the next student
 *  must not find someone else's code in the editor. */
export interface DraftKey {
  userId: number
  contestId: number
  problemId: number
  language: Language
}

const keyOf = ({ userId, contestId, problemId, language }: DraftKey) =>
  `draft:${userId}:${contestId}:${problemId}:${language}`

export const loadDraft = (key: DraftKey): string | null => localStorage.getItem(keyOf(key))

export function saveDraft(key: DraftKey, code: string): boolean {
  try {
    localStorage.setItem(keyOf(key), code)
    return true
  } catch {
    return false // storage is full or blocked
  }
}

export const clearDraft = (key: DraftKey) => localStorage.removeItem(keyOf(key))
