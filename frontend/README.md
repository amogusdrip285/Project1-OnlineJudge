# Frontend

React 18, TypeScript, Vite, MUI, TanStack Query, Monaco. English and Vietnamese, light and dark.

## Run

Node 24 (22.13 or newer works).

```bash
npm ci
npm run dev                          # http://localhost:5173 with mock data (student1 / 123456)
VITE_USE_MOCKS=false npm run dev     # against the API on http://localhost:8000
```

On Windows PowerShell: `$env:VITE_USE_MOCKS='false'; npm run dev`.

The mocks (`src/mocks`) cover the student pages and accept every solution. Admin pages and real
verdicts need the backend and the judge.

| Command                                               | What                                                                                                |
| ----------------------------------------------------- | --------------------------------------------------------------------------------------------------- |
| `npm test`                                            | unit and page tests (vitest, jsdom, mock API)                                                       |
| `npm run e2e`                                         | browser tests against the whole stack with fresh demo data; once: `npx playwright install chromium` |
| `npm run lint`, `npm run typecheck`, `npm run format` | eslint, tsc, prettier                                                                               |
| `npm run build`                                       | production files in `dist/`                                                                         |

## Where things are

| Path                 | What                                                                                                                                       |
| -------------------- | ------------------------------------------------------------------------------------------------------------------------------------------ |
| `src/api`            | `client.ts` (fetch, token, errors), `endpoints.ts` (one function per endpoint), `queries.ts` (caching, live submission status), `types.ts` |
| `src/pages`          | one file per route; `contest/`, `problem/` and `admin/` hold their parts                                                                   |
| `src/components`     | shared pieces; `BalloonRack` shows contest progress, `MonacoEditor` is loaded on demand                                                    |
| `src/lib`            | plain functions and hooks                                                                                                                  |
| `src/i18n`           | `en.json`, `vi.json`; a test checks that both have every key the code uses                                                                 |
| `src/theme/theme.ts` | colours, type and component defaults for both themes                                                                                       |
| `nginx.conf`         | production server: static files, `/api` proxy, security headers                                                                            |

## Rules worth knowing

- Every problem has a letter and a balloon colour (`lib/balloons.ts`). The balloon's height and
  fill show the points earned. The letter carries the meaning, the colour is decoration.
- Import icons one by one (`@mui/icons-material/AddRounded`). Importing from the package root loads
  thousands of files and makes tests and the dev server slow.
- The production page allows no inline scripts and no scripts from other sites (CSP in
  `nginx.conf`), so libraries must be bundled, not loaded from a CDN.
- Known API error codes are translated under `errors.*`; the API itself answers in English.
