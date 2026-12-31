import { defineConfig, devices } from '@playwright/test'

// Needs the API, a judge and freshly seeded data (see README). The browser talks to the real stack.
export default defineConfig({
  testDir: 'e2e',
  timeout: 45_000,
  expect: { timeout: 20_000 },
  // The API limits how often one student may submit, so the files share the students out.
  workers: 3,
  fullyParallel: false,
  retries: process.env.CI ? 1 : 0,
  reporter: process.env.CI ? [['list'], ['html', { open: 'never' }]] : 'list',
  use: {
    ...devices['Desktop Chrome'],
    baseURL: 'http://localhost:5173',
    locale: 'en-GB',
    trace: 'retain-on-failure',
  },
  webServer: {
    command: 'npm run dev -- --port 5173 --strictPort',
    url: 'http://localhost:5173',
    env: { VITE_USE_MOCKS: 'false' },
    reuseExistingServer: true,
  },
})
