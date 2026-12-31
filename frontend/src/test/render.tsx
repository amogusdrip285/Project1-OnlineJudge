import { render } from '@testing-library/react'
import { MemoryRouter } from 'react-router-dom'

import { createQueryClient } from '../api/queryClient'
import { TOKEN_KEY } from '../api/client'
import App from '../App'
import { AppProviders } from '../AppProviders'

export function renderApp(path: string, userId?: number) {
  if (userId !== undefined) localStorage.setItem(TOKEN_KEY, `mock-${userId}`)
  return render(
    <MemoryRouter
      initialEntries={[path]}
      future={{ v7_startTransition: true, v7_relativeSplatPath: true }}
    >
      <AppProviders client={createQueryClient()}>
        <App />
      </AppProviders>
    </MemoryRouter>,
  )
}
export const ADMIN = 1
export const STUDENT = 2
