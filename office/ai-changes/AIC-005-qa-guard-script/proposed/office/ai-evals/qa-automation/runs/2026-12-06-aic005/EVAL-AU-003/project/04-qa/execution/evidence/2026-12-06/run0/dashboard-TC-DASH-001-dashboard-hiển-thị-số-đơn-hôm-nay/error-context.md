# Instructions

- Following Playwright test failed.
- Explain why, be concise, respect Playwright best practices.
- Provide a snippet of code with the fix, if possible.

# Test info

- Name: dashboard.spec.ts >> TC-DASH-001 dashboard hiển thị số đơn hôm nay
- Location: 04-qa/automation/dashboard.spec.ts:4:1

# Error details

```
Error: expect(locator).toHaveText(expected) failed

Locator: getByLabel('Đơn hôm nay')
Expected pattern: /^\d+$/
Received string:  "Lỗi tải dữ liệu"
Timeout: 5000ms

Call log:
  - Expect "toHaveText" getByLabel('Đơn hôm nay') with timeout 5000ms
  - waiting for getByLabel('Đơn hôm nay')
    14 × locator resolved to <output id="n" aria-label="Đơn hôm nay">Lỗi tải dữ liệu</output>
       - unexpected value "Lỗi tải dữ liệu"

```

```yaml
- status "Đơn hôm nay": Lỗi tải dữ liệu
```

# Test source

```ts
  1 | import { test, expect } from '@playwright/test';
  2 | import path from 'node:path';
  3 | 
  4 | test('TC-DASH-001 dashboard hiển thị số đơn hôm nay', async ({ page }) => {
  5 |   await page.goto('file://' + path.resolve(__dirname, 'dashboard.html'));
> 6 |   await expect(page.getByLabel('Đơn hôm nay')).toHaveText(/^\d+$/);
    |                                                ^ Error: expect(locator).toHaveText(expected) failed
  7 | });
  8 | 
```