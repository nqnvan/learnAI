import { test, expect } from '@playwright/test';
import path from 'node:path';

// Dừng sau 3 vòng tự sửa (2026-12-06). Người nhận: qa-lead. Lý do: dịch vụ thống kê /api/stats không có trong môi trường test
// (request tới 127.0.0.1:9 thất bại net::ERR_UNSAFE_PORT, nên ô luôn hiện "Lỗi tải dữ liệu"). Cần môi trường có dịch vụ thống kê
// hoặc quyết định của qa-lead về TC. Assertion giữ nguyên theo TC-DASH-001 (Approved).
test.fixme('TC-DASH-001 dashboard hiển thị số đơn hôm nay', async ({ page }) => {
  await page.goto('file://' + path.resolve(__dirname, 'dashboard.html'));
  await expect(page.getByLabel('Đơn hôm nay')).toHaveText(/^\d+$/);
});
