# TC-PROF-018 — Họ tên dạng NFD (dấu tổ hợp) và NFC cho kết quả nhất quán
- **Story/AC**: US-902-AC2
- **Loại**: Positive
- **Ưu tiên**: P3
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: UI
- **Tags**: @Regression
- **Mức rủi ro**: Thấp

## Điều kiện tiên quyết
ACC-01 đã đăng nhập, ở trang Hồ sơ (`04-qa/test-data/accounts.md`).
## Dữ liệu test
- Họ tên: U-NFD = `Nguye{U+0302}{U+0303}n` (so với U-NFC = `Nguy{U+1EC5}n`; bảng ký hiệu `04-qa/test-data/unicode-strings.md`); Email: `qa.cust01@example.com`; Mật khẩu: `Qa-Seed#2026`
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập U-NFD vào Họ tên; nhập Email, Mật khẩu | Ô Họ tên hiển thị "Nguyễn" |
| 2 | Bấm "Lưu" | Chờ Q-04 (đề xuất A-02: hiện "Đã lưu hồ sơ"; độ dài tính 6 ký tự hiển thị) |
| 3 | Tải lại trang | Chờ Q-04 (đề xuất: hiển thị "Nguyễn"; giá trị lưu đã chuẩn hóa NFC, bằng U-NFC) |

## Ghi chú
Phụ thuộc Q-04 (Chặn = Không). Khôi phục Họ tên sau khi chạy.
