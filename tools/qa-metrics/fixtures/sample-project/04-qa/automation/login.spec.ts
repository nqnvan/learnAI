import { test, expect } from '@playwright/test';
test('TC-LOG-001 đăng nhập đúng', async ({ page }) => {
  await expect(page.getByRole('heading', { name: 'Trang chủ' })).toBeVisible();
});
test('TC-LOG-002 sai mật khẩu', async ({ page }) => {
  await expect(page.getByRole('alert')).toHaveText('Sai mật khẩu');
});
test('TC-LOG-003 khóa tài khoản', {
  annotation: { type: 'quarantine', description: 'TC-LOG-003; flaky; người nhận qa-lead; hạn 2026-01-20' },
}, async ({ page }) => {
  test.fixme(true, 'TC-LOG-003 quá 3 vòng — qa-lead');
});
