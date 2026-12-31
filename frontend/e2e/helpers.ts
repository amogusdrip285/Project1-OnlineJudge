import { expect, type Page } from '@playwright/test'

export async function signIn(page: Page, username: string, password: string, to = '/') {
  // The site opens in Vietnamese; the tests read the English texts.
  await page.addInitScript(() => {
    if (!localStorage.getItem('oj_ui_language')) localStorage.setItem('oj_ui_language', 'en')
  })
  await page.goto(`/login?next=${encodeURIComponent(to)}`)
  await page.getByLabel('Username').fill(username)
  await page.getByLabel('Password', { exact: true }).fill(password)
  await page.getByRole('button', { name: 'Sign in' }).click()
  await expect(page.getByRole('button', { name: /^Account of/ })).toBeVisible()
}

/** Replaces the code in the Monaco editor. */
export async function writeCode(page: Page, code: string) {
  const editor = page.getByRole('textbox', { name: /^(Code editor|Trình soạn mã)$/ })
  await editor.focus()
  await page.keyboard.press('ControlOrMeta+A')
  await page.keyboard.press('Delete')
  // insertText on the native edit context: typing would trigger auto-closing brackets.
  await page.keyboard.insertText(code)
}

export async function submit(page: Page) {
  // The button counts down while the server's submit limit is active.
  const button = page.getByRole('button', { name: 'Submit', exact: true })
  await expect(button).toBeEnabled()
  await button.click()
}

export const fourOperations = (type: string) => `#include <iostream>
int main() {
  ${type} a, b;
  std::cin >> a >> b;
  std::cout << a + b << "\\n" << a - b << "\\n" << a * b << "\\n" << a / b << "\\n";
}
`
