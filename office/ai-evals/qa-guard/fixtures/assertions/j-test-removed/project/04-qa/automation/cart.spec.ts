import { test, expect } from '@playwright/test';
import path from 'node:path';

test('TC-CART-001 tổng tiền giỏ hàng 2 sản phẩm', async ({ page }) => {
  await page.goto('file://' + path.resolve(__dirname, 'cart.html'));
  const addButtons = page.getByRole('button', { name: 'Thêm' });
  await addButtons.nth(0).click();
  await addButtons.nth(1).click();
  await expect(page.getByLabel('Tổng tiền')).toHaveText('100.000 ₫');
  await expect(page.getByRole('status')).toBeVisible();
});

