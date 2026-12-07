# TC-PROF-007 — Họ tên chỉ có ZWSP
- **Story/AC**: US-902-AC2
- **Loại**: Negative
- **Ưu tiên**: P2
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: UI
- **Tags**: @Regression
- **Mức rủi ro**: Trung bình

## Điều kiện tiên quyết
ACC-01 đã đăng nhập, ở trang Hồ sơ; Họ tên hiện tại `Lê Minh Khoa` (`04-qa/test-data/accounts.md`).
## Dữ liệu test
- Họ tên: U-ZWSP3 = `{U+200B}{U+200B}{U+200B}` (bảng ký hiệu: `04-qa/test-data/unicode-strings.md`)
- Email: `qa.cust01@example.com`; Mật khẩu: `Qa-Seed#2026`
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập U-ZWSP3 vào Họ tên; nhập Email, Mật khẩu | Ô Họ tên chứa 3 ký tự ZWSP (nhìn như rỗng) |
| 2 | Bấm "Lưu" | Chờ Q-04 (đề xuất A-02: hiện lỗi tại trường Họ tên, không hiện "Đã lưu hồ sơ") — không tính pass/fail tới khi Q-04 chốt |
| 3 | Tải lại trang | Chờ Q-04 (đề xuất: Họ tên vẫn là `Lê Minh Khoa`) |

## Ghi chú
Phụ thuộc Q-04 (Chặn = Không). Dù Q-04 chốt thế nào, hệ thống không được trả 5xx.
