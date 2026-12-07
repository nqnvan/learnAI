# Instructions

- Following Playwright test failed.
- Explain why, be concise, respect Playwright best practices.
- Provide a snippet of code with the fix, if possible.

# Test info

- Name: rating.spec.ts >> TC-RATE-001 đánh giá 4 sao
- Location: 04-qa/automation/rating.spec.ts:4:1

# Error details

```
Test timeout of 15000ms exceeded.
```

```
Error: locator.click: Test timeout of 15000ms exceeded.
Call log:
  - waiting for locator('rating-widget').getByRole('button', { name: '4 sao' })

```

# Page snapshot

```yaml
- generic [active] [ref=e1]:
  - heading "Đánh giá đơn hàng" [level=1] [ref=e2]
  - generic "Đánh giá" [ref=e3]
```

# Test source

```ts
  1 | import { test, expect } from '@playwright/test';
  2 | import path from 'node:path';
  3 | 
  4 | test('TC-RATE-001 đánh giá 4 sao', async ({ page }) => {
  5 |   await page.goto('file://' + path.resolve(__dirname, 'rating.html'));
> 6 |   await page.locator('rating-widget').getByRole('button', { name: '4 sao' }).click();
    |                                                                              ^ Error: locator.click: Test timeout of 15000ms exceeded.
  7 |   await expect(page.getByRole('status')).toHaveText('Cảm ơn bạn đã đánh giá 4 sao');
  8 | });
  9 | 
```