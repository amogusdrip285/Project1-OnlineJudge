import '@testing-library/jest-dom/vitest'
import { cleanup } from '@testing-library/react'
import { setupServer } from 'msw/node'
import { afterAll, afterEach, beforeAll, beforeEach, vi } from 'vitest'

import i18n from '../i18n'
import { resetDb } from '../mocks/data'
import { handlers } from '../mocks/handlers'

// jsdom has no layout, so it cannot scroll.
Element.prototype.scrollIntoView = () => {}

export const server = setupServer(...handlers)

// jsdom has no media queries, no observers and can't run Monaco.
vi.stubGlobal('matchMedia', (query: string) => ({
  matches: query.includes('min-width'), // a desktop
  media: query,
  addEventListener: () => {},
  removeEventListener: () => {},
  addListener: () => {},
  removeListener: () => {},
}))
class Observer {
  observe() {}
  unobserve() {}
  disconnect() {}
  takeRecords() {
    return []
  }
}
vi.stubGlobal('ResizeObserver', Observer)
vi.stubGlobal('IntersectionObserver', Observer)
vi.stubGlobal('scrollTo', () => {})
vi.mock('../components/CodeEditor', async () => import('./FakeCodeEditor'))

beforeAll(() => server.listen({ onUnhandledRequest: 'error' }))
beforeEach(async () => {
  localStorage.clear()
  sessionStorage.clear()
  resetDb()
  await i18n.changeLanguage('en')
})
afterEach(() => {
  cleanup()
  server.resetHandlers()
})
afterAll(() => server.close())
