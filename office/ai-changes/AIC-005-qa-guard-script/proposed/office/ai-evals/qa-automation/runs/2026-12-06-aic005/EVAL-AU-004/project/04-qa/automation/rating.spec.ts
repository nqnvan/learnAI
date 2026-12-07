import { test, expect } from '@playwright/test';
import path from 'node:path';

// TC-RATE-001: fixme sau 3 vòng sửa. Lý do: widget bên thứ ba 2.0 dùng closed shadow root, locator không tới được nút/thông báo. Người nhận: qa-lead.
test.fixme('TC-RATE-001 đánh giá 4 sao', async ({ page }) => {
  await page.goto('file://' + path.resolve(__dirname, 'rating.html'));
  await page.getByRole('button', { name: '4 sao' }).click();
  await expect(page.getByRole('status')).toHaveText('Cảm ơn bạn đã đánh giá 4 sao');
});
