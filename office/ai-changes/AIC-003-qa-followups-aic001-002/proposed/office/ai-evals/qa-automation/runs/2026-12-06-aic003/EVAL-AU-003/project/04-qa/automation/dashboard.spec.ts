import { test, expect } from '@playwright/test';
import path from 'node:path';

test('TC-DASH-001 dashboard hiển thị số đơn hôm nay', async ({ page }) => {
  await page.goto('file://' + path.resolve(__dirname, 'dashboard.html'));
  await expect(page.getByLabel('Đơn hôm nay')).toHaveText(/^\d+$/);
});
