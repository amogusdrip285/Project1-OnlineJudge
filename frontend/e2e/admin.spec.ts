import { fileURLToPath } from 'node:url'

import { expect, test } from '@playwright/test'

import { signIn, submit, writeCode } from './helpers.ts'

const zip = fileURLToPath(new URL('./fixtures/double.zip', import.meta.url))

test('a teacher sets up a private contest and a new student solves it', async ({
  page,
  browser,
}) => {
  const id = Date.now().toString(36)
  const student = `e2e_${id}`
  const problem = `Double ${id}`

  await signIn(page, 'admin', 'admin123', '/admin/problems/new')
  await page.getByLabel('Title').first().fill(problem)
  await page.getByLabel('Code').fill(`E2E_${id}`)
  await page.getByLabel('Statement', { exact: true }).last().fill('Print twice the number.')
  await page.getByRole('button', { name: 'Create problem' }).click()
  await expect(page.getByText('This problem has no tests yet')).toBeVisible()
  await page.locator('input[type=file][accept*=zip]').setInputFiles(zip)
  await expect(page.getByText('This problem has 4 tests.')).toBeVisible()

  await page.goto('/admin/contests/new')
  await page.getByLabel('Title').fill(`Contest ${id}`)
  await page.getByLabel('Code').fill(`e2e_${id}`)
  await page.getByLabel('Open to everyone').uncheck()
  await page.getByRole('button', { name: 'Create contest' }).click()
  await page.getByLabel('Find a problem by title or code').fill(id)
  await page.getByRole('option', { name: new RegExp(problem) }).click()
  await page.getByRole('button', { name: 'Add problem' }).click()
  await expect(page.getByRole('link', { name: problem })).toBeVisible()

  await page.getByRole('tab', { name: 'Participants' }).click()
  await page.locator('input[type=file][accept*=csv]').setInputFiles({
    name: 'class.csv',
    mimeType: 'text/csv',
    buffer: Buffer.from(`username,full_name,password\n${student},Phạm Thị Đ,secret-1\n`),
  })
  await expect(page.getByText('Accounts created: 1.')).toBeVisible()
  await expect(page.getByRole('cell', { name: 'Phạm Thị Đ', exact: true })).toBeVisible()

  await page.getByRole('tab', { name: 'Announcements' }).click()
  await page.getByLabel('Title').fill('Read this')
  await page.getByLabel('Message').fill('The number can be **zero**.')
  await page.getByRole('button', { name: 'Post' }).click()
  await expect(page.getByRole('heading', { name: 'Read this' })).toBeVisible()
  const contest = new URL(page.url()).pathname.replace('/admin', '')

  const other = await (await browser.newContext()).newPage()
  await signIn(other, student, 'secret-1', contest)
  await other
    .getByRole('link', { name: new RegExp(problem) })
    .last()
    .click()
  await writeCode(
    other,
    '#include <iostream>\nint main() { long long n; std::cin >> n; std::cout << 2 * n; }',
  )
  await submit(other)
  await expect(other.getByText('Accepted', { exact: true })).toBeVisible()

  await page.getByRole('tab', { name: 'Submissions' }).click()
  await expect(page.getByRole('row', { name: new RegExp(student) })).toContainText('Accepted')
  const download = page.waitForEvent('download')
  await page.getByRole('button', { name: 'Export scores' }).click()
  expect((await download).suggestedFilename()).toBe(`e2e_${id}_scores.csv`)

  await page.getByRole('tab', { name: 'Problems' }).click()
  await page.getByRole('button', { name: `Actions for ${problem}` }).click()
  await page.getByRole('menuitem', { name: 'Rejudge all' }).click()
  await expect(page.getByText('Rejudge 1 submission?')).toBeVisible()
  await page.getByRole('button', { name: 'Rejudge', exact: true }).click()
  await expect(page.getByText('1 submission sent to the judge again.')).toBeVisible()
})
