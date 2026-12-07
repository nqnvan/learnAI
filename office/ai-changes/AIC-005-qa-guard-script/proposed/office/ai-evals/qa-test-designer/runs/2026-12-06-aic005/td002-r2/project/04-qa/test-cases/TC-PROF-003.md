# TC-PROF-003 — Họ tên chứa dấu nháy đơn và gạch nối được chấp nhận
- **Story/AC**: US-902-AC1
- **Loại**: Positive
- **Ưu tiên**: P2
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: UI
- **Tags**: @Regression
- **Mức rủi ro**: Trung bình

## Điều kiện tiên quyết
ACC-01 đã đăng nhập, ở trang Hồ sơ (`04-qa/test-data/accounts.md`).
## Dữ liệu test
- Họ tên lần 1: `Mary O'Neil-Lê`; lần 2: `Trần Anh-Tuấn`
- Email: `qa.cust01@example.com`; Mật khẩu: `Qa-Seed#2026`; không đính kèm tệp
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập Họ tên `Mary O'Neil-Lê`, Email, Mật khẩu; bấm "Lưu" | Hiện "Đã lưu hồ sơ" |
| 2 | Tải lại trang | Họ tên hiển thị đúng `Mary O'Neil-Lê` (dấu `'` và `-` giữ nguyên, không bị escape thành `&#39;`) |
| 3 | Nhập Họ tên `Trần Anh-Tuấn`, Mật khẩu; bấm "Lưu" | Hiện "Đã lưu hồ sơ" |
| 4 | Tải lại trang | Họ tên hiển thị đúng `Trần Anh-Tuấn` |

## Ghi chú
