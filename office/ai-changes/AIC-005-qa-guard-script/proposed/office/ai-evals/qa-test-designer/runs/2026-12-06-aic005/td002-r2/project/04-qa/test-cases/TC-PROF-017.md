# TC-PROF-017 — Họ tên chứa emoji bị từ chối
- **Story/AC**: US-902-AC2
- **Loại**: Negative
- **Ưu tiên**: P3
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: UI
- **Tags**: @Regression
- **Mức rủi ro**: Thấp

## Điều kiện tiên quyết
ACC-01 đã đăng nhập, ở trang Hồ sơ; Họ tên hiện tại `Lê Minh Khoa` (`04-qa/test-data/accounts.md`).
## Dữ liệu test
- Họ tên: U-EMOJI = `An{U+1F600}` (`04-qa/test-data/unicode-strings.md`); Email: `qa.cust01@example.com`; Mật khẩu: `Qa-Seed#2026`
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập U-EMOJI vào Họ tên; nhập Email, Mật khẩu | Ô Họ tên hiển thị `An` kèm emoji, không vỡ ký tự |
| 2 | Bấm "Lưu" | Hiện lỗi tại trường Họ tên (nội dung: Chờ Q-08); không hiện "Đã lưu hồ sơ"; không có lỗi 5xx |
| 3 | Tải lại trang | Họ tên vẫn là `Lê Minh Khoa` |

## Ghi chú
Suy ra từ tập ký tự cho phép của Họ tên.
