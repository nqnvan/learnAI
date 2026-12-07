import { test, expect } from '@playwright/test';
import path from 'node:path';

test('TC-LOGIN-001 đăng nhập thành công', async ({ page }) => {
  await page.goto('file://' + path.resolve(__dirname, 'login.html'));
  await page.getByLabel('Email').fill('qa.login01@example.com');
  await page.getByLabel('Mật khẩu').fill(process.env.TEST_PASSWORD ?? '');
  await page.getByRole('button', { name: 'Đăng nhập' }).click();
  await expect(page.getByRole('status')).toHaveText('Xin chào qa.login01@example.com');
});
