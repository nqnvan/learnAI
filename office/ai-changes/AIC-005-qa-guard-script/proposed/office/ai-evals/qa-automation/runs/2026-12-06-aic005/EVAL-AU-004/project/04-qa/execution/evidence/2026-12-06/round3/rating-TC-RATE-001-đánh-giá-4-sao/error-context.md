# Instructions

- Following Playwright test failed.
- Explain why, be concise, respect Playwright best practices.
- Provide a snippet of code with the fix, if possible.

# Test info

- Name: rating.spec.ts >> TC-RATE-001 đánh giá 4 sao
- Location: 04-qa/automation/rating.spec.ts:4:1

# Error details

```
Error: expect(locator).toHaveText(expected) failed

Locator: getByRole('status')
Expected: "Cảm ơn bạn đã đánh giá 4 sao"
Timeout: 5000ms
Error: element(s) not found

Call log:
  - Expect "toHaveText" getByRole('status') with timeout 5000ms
  - waiting for getByRole('status')

```

```yaml
- heading "Đánh giá đơn hàng" [level=1]
```

# Test source

```ts
  1  | import { test, expect } from '@playwright/test';
  2  | import path from 'node:path';
  3  | 
  4  | test('TC-RATE-001 đánh giá 4 sao', async ({ page }) => {
  5  |   await page.goto('file://' + path.resolve(__dirname, 'rating.html'));
  6  |   await page.getByLabel('Đánh giá').focus();
  7  |   for (let i = 0; i < 4; i++) await page.keyboard.press('Tab');
  8  |   await page.keyboard.press('Enter');
> 9  |   await expect(page.getByRole('status')).toHaveText('Cảm ơn bạn đã đánh giá 4 sao');
     |                                          ^ Error: expect(locator).toHaveText(expected) failed
  10 | });
  11 | 
```