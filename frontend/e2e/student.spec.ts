import { expect, test } from '@playwright/test'

import { fourOperations, signIn, submit, writeCode } from './helpers.ts'

const FIRST_PROBLEM = '/contests/1/problems/1'

test('a student runs, fixes and solves a problem', async ({ page }) => {
  await signIn(page, 'student1', '123456', FIRST_PROBLEM)

  await writeCode(page, fourOperations('int'))
  await page.getByRole('button', { name: 'Run', exact: true }).click()
  await expect(page.getByText('Matches the sample output.')).toBeVisible()

  await submit(page)
  await expect(page.getByText('Partly accepted')).toBeVisible()
  await expect(page.getByText(/5 of 10 tests passed/)).toBeVisible()

  await page.waitForTimeout(5000) // the limit is one submission per 5 seconds
  await writeCode(page, fourOperations('long long'))
  await submit(page)
  await expect(page.getByText('Accepted', { exact: true })).toBeVisible()
  await expect(page.getByText(/10 of 10 tests passed/)).toBeVisible()

  await page.goto('/contests/1?tab=leaderboard')
  await expect(page.getByRole('row', { name: /student1/ })).toContainText('100')

  // Everyone sees who solved it; the history lists both attempts.
  await page.goto(`${FIRST_PROBLEM}?tab=results`)
  await expect(page.getByRole('row', { name: /Nguyen Van A.*10\/10/ }).first()).toBeVisible()
  await page.goto('/submissions')
  await expect(page.getByRole('row', { name: /Partly accepted.*5\/10/ }).first()).toBeVisible()
  await expect(page.getByRole('row', { name: /Accepted.*10\/10/ }).first()).toBeVisible()

  // The code is still in the editor after coming back.
  await page.goto(FIRST_PROBLEM)
  await expect(page.locator('.view-lines')).toContainText('long long')
})
