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
  6  |   const box = (await page.locator('rating-widget').boundingBox())!;
  7  |   await page.mouse.click(box.x + 4 * 12, box.y + 10);
> 8  |   await expect(page.getByRole('status')).toHaveText('Cảm ơn bạn đã đánh giá 4 sao');
     |                                          ^ Error: expect(locator).toHaveText(expected) failed
  9  | });
  10 | 
```