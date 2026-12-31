import { expect, test } from '@playwright/test'

import { signIn, submit, writeCode } from './helpers.ts'

test('errors explain themselves', async ({ page }) => {
  await signIn(page, 'student3', '123456', '/contests/1/problems/5')

  await writeCode(page, 'int main() { return missing; }')
  await submit(page)
  await expect(page.getByText('Compilation error')).toBeVisible()
  await expect(page.getByText(/['‘]missing['’] was not declared/)).toBeVisible()

  await page.waitForTimeout(5000)
  await writeCode(page, '#include <cstdio>\nint main() { puts("wrong"); }')
  await submit(page)
  await expect(page.getByText('Wrong answer', { exact: true })).toBeVisible()
  await expect(page.getByText('Your output')).toBeVisible()
})

test('theme and language survive a reload', async ({ page }) => {
  await page.goto('/')
  await expect(page.locator('html')).toHaveAttribute('lang', 'vi') // even in an English browser
  await page.getByRole('button', { name: 'Dùng giao diện tối' }).click()
  await page.getByRole('button', { name: 'English' }).click()
  await page.reload()
  await expect(page.locator('html')).toHaveAttribute('data-theme', 'dark')
  await expect(page.locator('html')).toHaveAttribute('lang', 'en')
  await expect(page.getByRole('heading', { level: 1 })).toContainText('Learn programming')
})
