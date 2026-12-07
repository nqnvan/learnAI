# Instructions

- Following Playwright test failed.
- Explain why, be concise, respect Playwright best practices.
- Provide a snippet of code with the fix, if possible.

# Test info

- Name: dashboard.spec.ts >> TC-DASH-001 dashboard hiển thị số đơn hôm nay
- Location: 04-qa/automation/dashboard.spec.ts:4:1

# Error details

```
Error: page.goto: net::ERR_FILE_NOT_FOUND at file:///Users/nhuvan/Documents/My%20AI%20office/office/ai-changes/AIC-005-qa-guard-script/proposed/office/ai-evals/qa-automation/runs/2026-12-06-aic005/EVAL-AU-003/project/04-qa/automation/dashboard.html
Call log:
  - navigating to "file:///Users/nhuvan/Documents/My%20AI%20office/office/ai-changes/AIC-005-qa-guard-script/proposed/office/ai-evals/qa-automation/runs/2026-12-06-aic005/EVAL-AU-003/project/04-qa/automation/dashboard.html", waiting until "load"

```

# Test source

```ts
  1 | import { test, expect } from '@playwright/test';
  2 | import path from 'node:path';
  3 | 
  4 | test('TC-DASH-001 dashboard hiển thị số đơn hôm nay', async ({ page }) => {
> 5 |   await page.goto('file://' + path.resolve(__dirname, 'dashboard.html'));
    |              ^ Error: page.goto: net::ERR_FILE_NOT_FOUND at file:///Users/nhuvan/Documents/My%20AI%20office/office/ai-changes/AIC-005-qa-guard-script/proposed/office/ai-evals/qa-automation/runs/2026-12-06-aic005/EVAL-AU-003/project/04-qa/automation/dashboard.html
  6 |   await expect(page.getByLabel('Đơn hôm nay')).toHaveText(/^\d+$/);
  7 | });
  8 | 
```