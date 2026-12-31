import { expect, test } from '@playwright/test'

test('a visitor creates an account; the same mailbox cannot make another one', async ({ page }) => {
  const name = `reg_${Date.now().toString(36)}`
  const fill = async (username: string, email: string) => {
    await page.getByLabel('Họ và tên').fill('Lê Thị Bình')
    await page.getByLabel('Tên đăng nhập').fill(username)
    await page.getByLabel('Email').fill(email)
    await page.getByLabel('Mật khẩu', { exact: true }).fill('secret123')
    await page.getByRole('button', { name: 'Đăng ký' }).click()
  }
  await page.goto('/')
  await page.getByRole('link', { name: 'Tạo tài khoản' }).click()
  await fill(name, `${name}@school.edu.vn`)
  const account = page.getByRole('button', { name: /^Tài khoản/ })
  await expect(account).toBeVisible()

  await page.evaluate(() => localStorage.clear())
  await page.goto('/register')
  await fill(`${name}_2`, `${name}+again@School.edu.vn`)
  await expect(page.getByText('Email này đã có tài khoản.', { exact: false })).toBeVisible()
  await expect(account).toBeHidden()
})
