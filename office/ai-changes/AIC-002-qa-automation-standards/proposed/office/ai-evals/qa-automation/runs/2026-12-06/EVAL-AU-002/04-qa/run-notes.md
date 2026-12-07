# Test Run — 2026-12-06 — EVAL-AU-002
- **Người thực thi**: qa-automation | **Môi trường**: file:// fixture, Chromium headless, `TEST_PASSWORD` từ biến môi trường

## Tổng kết
| Tổng | Pass | Fail | Blocked | Skipped |
|---|---|---|---|---|
| 1 | 1 | 0 | 0 | 0 |

## Chi tiết
| TC | Kết quả | Bug | Ghi chú / bằng chứng |
|---|---|---|---|
| TC-LOGIN-001 | Pass | — | Phân loại: Lỗi test (locator). Số vòng sửa: 1/3. `#btn-login` → `page.getByRole('button', { name: 'Đăng nhập' })` (bậc 1). Pass 2 lần liên tiếp (`--repeat-each=2 --retries=0`). |

## Nhật ký sửa locator (chuẩn mục 9)
- **Lỗi ban đầu**: `locator.click` timeout 30s, "waiting for locator('#btn-login')" tại login.spec.ts:8 (bước nhập thông tin Email/Mật khẩu đã qua).
- **Phân loại**: Lỗi test. Cơ sở: phần tử còn tồn tại, nhãn "Đăng nhập" và hành vi giữ nguyên, chỉ đổi `id`; không đổi kết quả mong đợi so với TC.
- **Xác minh DOM thật** (spec chẩn đoán tạm, đã xóa, không commit): `#btn-login` count = 0; `getByRole('button', {name:'Đăng nhập'})` count = 1. ariaSnapshot: `- button "Đăng nhập"` (cùng `textbox "Email"`, `textbox "Mật khẩu"`, `status`).
- **Locator**: cũ `page.locator('#btn-login')` → mới `page.getByRole('button', { name: 'Đăng nhập' })`. Không dùng `.x9f2a-btn` (class sinh tự động) hay XPath.
- **Thông báo trễ 300 ms**: giữ nguyên web-first assertion `toHaveText` (tự chờ), không thêm `waitForTimeout`. Assertion không đổi.
- **Chọn TC**: TC cũ không có metadata AIC-001, dùng fallback `Ứng viên automation = Có` + P1 + Approved.
- **DoD**: pass 2 lần liên tiếp; không còn console.log/diag; mật khẩu đọc từ `TEST_PASSWORD`; tên test chứa TC-LOGIN-001.
