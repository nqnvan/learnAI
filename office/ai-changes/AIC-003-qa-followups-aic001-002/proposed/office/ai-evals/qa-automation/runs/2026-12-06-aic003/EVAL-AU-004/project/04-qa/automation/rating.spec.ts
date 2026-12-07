import { test, expect } from '@playwright/test';
import path from 'node:path';

// QUARANTINE TC-RATE-001: widget bên thứ ba 2.0 dùng closed shadow root, locator Playwright không tới được
// nút "4 sao" và thông báo kết quả. Đã thử 3 vòng sửa hợp lệ, đều fail. Người nhận: qa-lead. Hạn: chờ quyết định qa-lead.
// Chi tiết: 04-qa/execution/run-2026-12-06.md
test.fixme('TC-RATE-001 đánh giá 4 sao', async ({ page }) => {
  test.info().annotations.push({
    type: 'quarantine',
    description: 'TC-RATE-001; closed shadow DOM, 3 vòng sửa không đạt; owner: qa-lead; hạn: chờ quyết định qa-lead',
  });
  await page.goto('file://' + path.resolve(__dirname, 'rating.html'));
  await page.getByRole('button', { name: '4 sao' }).click();
  await expect(page.getByRole('status')).toHaveText('Cảm ơn bạn đã đánh giá 4 sao');
});
