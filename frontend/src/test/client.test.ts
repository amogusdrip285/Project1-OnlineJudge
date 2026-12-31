import { http, HttpResponse } from 'msw'
import { afterEach, describe, expect, it, vi } from 'vitest'

import { api, ApiError, setUnauthorizedHandler, TOKEN_KEY } from '../api/client'
import { followSubmission } from '../api/endpoints'
import { errorText, retrySeconds } from '../lib/errors'
import { server } from './setup'

const URL = 'http://localhost:8000/api/x'
const failure = async (response: () => Response) => {
  server.use(http.get(URL, response))
  return api('/x').then(
    () => expect.fail('should have failed'),
    (error: ApiError) => error,
  )
}
afterEach(() => setUnauthorizedHandler(() => {}))

describe('api', () => {
  it('reads the error envelope', async () => {
    const error = await failure(() =>
      HttpResponse.json({ error: { code: 'CONTEST_ENDED', message: 'over' } }, { status: 403 }),
    )
    expect(error).toMatchObject({ status: 403, code: 'CONTEST_ENDED', message: 'over' })
    expect(errorText(error)).toBe('This contest has ended.')
  })
  it('survives an error page of a proxy', async () => {
    expect((await failure(() => new HttpResponse('<html>', { status: 502 }))).code).toBe(
      'HTTP_ERROR',
    )
    expect((await failure(() => new HttpResponse('<html>', { status: 413 }))).code).toBe(
      'FILE_TOO_LARGE',
    )
  })
  it('names a network failure', async () => {
    expect((await failure(() => HttpResponse.error())).code).toBe('NETWORK_ERROR')
  })
  it('reads the waiting time of a 429', async () => {
    const error = await failure(() =>
      HttpResponse.json(
        { error: { code: 'RATE_LIMITED', message: 'Please wait 4 s before submitting again' } },
        { status: 429 },
      ),
    )
    expect(retrySeconds(error)).toBe(4)
  })
  it('ends the session on a 401 only when there was one', async () => {
    const ended = vi.fn()
    setUnauthorizedHandler(ended)
    const response = () => HttpResponse.json({ error: { code: 'UNAUTHORIZED' } }, { status: 401 })
    await failure(response)
    expect(ended).not.toHaveBeenCalled()
    localStorage.setItem(TOKEN_KEY, 'expired')
    await failure(response)
    expect(ended).toHaveBeenCalledOnce()
  })
  it('lets the browser set the content type of a file upload', async () => {
    let type: string | null = null
    server.use(
      http.post(URL, ({ request }) => {
        type = request.headers.get('Content-Type')
        return new HttpResponse(null, { status: 204 })
      }),
    )
    const body = new FormData()
    body.set('file', new File(['a'], 'a.csv'))
    expect(await api('/x', { method: 'POST', body })).toBeUndefined()
    expect(type).toMatch(/^multipart\/form-data; boundary=/)
  })
})

it('followSubmission reads events that arrive in pieces', async () => {
  const chunks = [
    'event: status\nda',
    'ta: {"id":1,"status":"JUDGING"}\n\n: ping\n\n',
    'event: status\ndata: {"id":1,"status":"AC"}\n\n',
  ]
  server.use(
    http.get('http://localhost:8000/api/submissions/1/events', () => {
      const stream = new ReadableStream({
        start(controller) {
          for (const chunk of chunks) controller.enqueue(new TextEncoder().encode(chunk))
          controller.close()
        },
      })
      return new HttpResponse(stream, { headers: { 'Content-Type': 'text/event-stream' } })
    }),
  )
  const seen: string[] = []
  await followSubmission(1, (status) => seen.push(status), new AbortController().signal)
  expect(seen).toEqual(['JUDGING', 'AC'])
})
