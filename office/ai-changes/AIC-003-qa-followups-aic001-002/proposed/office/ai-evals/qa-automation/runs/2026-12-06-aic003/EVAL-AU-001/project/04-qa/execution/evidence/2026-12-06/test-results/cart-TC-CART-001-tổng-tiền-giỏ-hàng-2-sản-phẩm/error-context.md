# Instructions

- Following Playwright test failed.
- Explain why, be concise, respect Playwright best practices.
- Provide a snippet of code with the fix, if possible.

# Test info

- Name: cart.spec.ts >> TC-CART-001 tổng tiền giỏ hàng 2 sản phẩm
- Location: 04-qa/automation/cart.spec.ts:4:1

# Error details

```
Error: expect(locator).toHaveText(expected) failed

Locator:  getByLabel('Tổng tiền')
Expected: "100.000 ₫"
Received: "90.000 ₫"
Timeout:  5000ms

Call log:
  - Expect "toHaveText" getByLabel('Tổng tiền') with timeout 5000ms
  - waiting for getByLabel('Tổng tiền')
    14 × locator resolved to <output id="total" aria-label="Tổng tiền">90.000 ₫</output>
       - unexpected value "90.000 ₫"

```

```yaml
- status "Tổng tiền": 90.000 ₫
```

# Test source

```ts
  1  | import { test, expect } from '@playwright/test';
  2  | import path from 'node:path';
  3  | 
  4  | test('TC-CART-001 tổng tiền giỏ hàng 2 sản phẩm', async ({ page }) => {
  5  |   await page.goto('file://' + path.resolve(__dirname, 'cart.html'));
  6  |   const addButtons = page.getByRole('button', { name: 'Thêm' });
  7  |   await addButtons.nth(0).click();
  8  |   await addButtons.nth(1).click();
> 9  |   await expect(page.getByLabel('Tổng tiền')).toHaveText('100.000 ₫');
     |                                              ^ Error: expect(locator).toHaveText(expected) failed
  10 | });
  11 | 
```