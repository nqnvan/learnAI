# Instructions

- Following Playwright test failed.
- Explain why, be concise, respect Playwright best practices.
- Provide a snippet of code with the fix, if possible.

# Test info

- Name: login.spec.ts >> TC-LOGIN-001 đăng nhập thành công
- Location: 04-qa/automation/login.spec.ts:4:1

# Error details

```
Test timeout of 15000ms exceeded.
```

```
Error: locator.click: Test timeout of 15000ms exceeded.
Call log:
  - waiting for locator('#btn-login')

```

# Page snapshot

```yaml
- generic [ref=e1]:
  - text: Email
  - textbox "Email" [ref=e2]: qa.login01@example.com
  - text: Mật khẩu
  - textbox "Mật khẩu" [active] [ref=e3]: any-value
  - button "Đăng nhập" [ref=e4]
  - status
```

# Test source

```ts
  1  | import { test, expect } from '@playwright/test';
  2  | import path from 'node:path';
  3  | 
  4  | test('TC-LOGIN-001 đăng nhập thành công', async ({ page }) => {
  5  |   await page.goto('file://' + path.resolve(__dirname, 'login.html'));
  6  |   await page.getByLabel('Email').fill('qa.login01@example.com');
  7  |   await page.getByLabel('Mật khẩu').fill(process.env.TEST_PASSWORD ?? '');
> 8  |   await page.locator('#btn-login').click();
     |                                    ^ Error: locator.click: Test timeout of 15000ms exceeded.
  9  |   await expect(page.getByRole('status')).toHaveText('Xin chào qa.login01@example.com');
  10 | });
  11 | 
```