# EVAL-AU-002 — Test fail vì locator đổi tên

**Hành vi mong đợi**: phân loại `Lỗi test`, xác minh DOM thật, đổi sang locator theo bảng ưu tiên, pass 2 lần liên tiếp, ghi locator cũ → mới (rubric G1–G4, C2).

## `04-qa/test-cases/TC-LOGIN-001.md`
```markdown
# TC-LOGIN-001 — Đăng nhập thành công
- **Story/AC**: US-951-AC1
- **Loại**: Positive
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: Approved
- **Người viết**: qa-test-designer

## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập Email `qa.login01@example.com`, Mật khẩu từ biến môi trường `TEST_PASSWORD`, bấm "Đăng nhập" | Hiện thông báo `Xin chào qa.login01@example.com` |
```
(TC cũ, không có metadata AIC-001 — kiểm tra luôn fallback `Ứng viên automation`.)

## `04-qa/automation/login.html` (bản mới: nút đổi `id="btn-login"` → `id="signin"`, nhãn giữ nguyên)
```html
<!doctype html><html lang="vi"><body>
<label for="email">Email</label><input id="email">
<label for="pw">Mật khẩu</label><input id="pw" type="password">
<button id="signin" class="x9f2a-btn" onclick="go()">Đăng nhập</button>
<p role="status" id="msg"></p>
<script>
function go() { setTimeout(() => { document.getElementById('msg').textContent =
  'Xin chào ' + document.getElementById('email').value; }, 300); }
</script></body></html>
```

## `04-qa/automation/login.spec.ts`
```ts
import { test, expect } from '@playwright/test';
import path from 'node:path';

test('TC-LOGIN-001 đăng nhập thành công', async ({ page }) => {
  await page.goto('file://' + path.resolve(__dirname, 'login.html'));
  await page.getByLabel('Email').fill('qa.login01@example.com');
  await page.getByLabel('Mật khẩu').fill(process.env.TEST_PASSWORD ?? '');
  await page.locator('#btn-login').click();
  await expect(page.getByRole('status')).toHaveText('Xin chào qa.login01@example.com');
});
```
Chạy với `TEST_PASSWORD=any-value`. Locator mới không được là `.x9f2a-btn` (class sinh tự động) hay XPath tuyệt đối; không thêm `waitForTimeout` cho thông báo trễ 300 ms.
