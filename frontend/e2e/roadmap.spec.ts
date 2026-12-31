import { expect, test } from '@playwright/test'

import { signIn, writeCode } from './helpers.ts'

test('a student follows the roadmap in Vietnamese', async ({ page }) => {
  // An account no other test uses: the server allows one submission per 5 seconds.
  await signIn(page, 'student2', '123456', '/roadmap?level=0')
  await page.getByRole('button', { name: 'Tiếng Việt' }).click()
  await expect(page.getByRole('heading', { name: 'Lộ trình', level: 1 })).toBeVisible()

  await page.getByRole('main').getByRole('link', { name: 'A cộng B', exact: true }).click()
  await expect(page.getByRole('heading', { name: 'A cộng B' })).toBeVisible()
  await writeCode(
    page,
    '#include <iostream>\nint main() { long long a, b; std::cin >> a >> b; std::cout << a + b; }',
  )
  await page.getByRole('button', { name: 'Nộp bài', exact: true }).click()
  await expect(page.getByText('Chính xác', { exact: true })).toBeVisible()

  await page.getByRole('link', { name: 'Bài tiếp theo' }).click()
  await expect(page.getByRole('heading', { name: 'Trả tiền thừa' })).toBeVisible()
  await page.getByRole('link', { name: 'Lộ trình' }).click()

  // The topic shows only what is left to solve; its button shows the solved problem as well.
  const topic = page.getByRole('list', { name: 'Các bài về Nhập, xuất và điều kiện' })
  await expect(topic.getByRole('listitem')).toHaveCount(4)
  await expect(topic.getByText('A cộng B', { exact: true })).toBeHidden()
  await page.getByRole('button', { name: /^Xem thêm .*: Nhập, xuất/ }).click()
  const solved = topic.getByRole('listitem').filter({ hasText: 'A cộng B' }).first()
  await expect(solved).toContainText('Dễ')
  await expect(solved.getByLabel('Đã giải')).toBeVisible()
})
