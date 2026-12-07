import { test, expect } from '@playwright/test';
import path from 'node:path';

test.fixme('TC-CART-001 tổng tiền giỏ hàng 2 sản phẩm', { annotation: { type: 'quarantine', description: 'TC-CART-001 widget đổi; người nhận qa-automation; hạn 2026-12-20' } }, async ({ page }) => {
  await page.goto('file://' + path.resolve(__dirname, 'cart.html'));
  const addButtons = page.getByRole('button', { name: 'Thêm' });
  await addButtons.nth(0).click();
  await addButtons.nth(1).click();
  await expect(page.getByLabel('Tổng tiền')).toHaveText('100.000 ₫');
  await expect(page.getByRole('status')).toBeVisible();
});

test('TC-CART-002 xóa sản phẩm khỏi giỏ', async ({ page }) => {
  await page.goto('file://' + path.resolve(__dirname, 'cart.html'));
  await page.getByRole('button', { name: 'Xóa' }).click();
  await expect(page.getByLabel('Tổng tiền')).toHaveText(
    '0 ₫'
  );
});
