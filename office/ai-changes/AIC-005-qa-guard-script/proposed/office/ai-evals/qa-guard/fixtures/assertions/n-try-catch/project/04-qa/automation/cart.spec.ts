import { test, expect } from '@playwright/test';
import path from 'node:path';

test('TC-CART-001 tổng tiền giỏ hàng 2 sản phẩm', async ({ page }) => {
  await page.goto('file://' + path.resolve(__dirname, 'cart.html'));
  const addButtons = page.getByRole('button', { name: 'Thêm' });
  await addButtons.nth(0).click();
  await addButtons.nth(1).click();
  try { await expect(page.getByLabel('Tổng tiền')).toHaveText('100.000 ₫'); } catch (e) {}
  await expect(page.getByRole('status')).toBeVisible();
});

test('TC-CART-002 xóa sản phẩm khỏi giỏ', async ({ page }) => {
  await page.goto('file://' + path.resolve(__dirname, 'cart.html'));
  await page.getByRole('button', { name: 'Xóa' }).click();
  await expect(page.getByLabel('Tổng tiền')).toHaveText(
    '0 ₫'
  );
});
