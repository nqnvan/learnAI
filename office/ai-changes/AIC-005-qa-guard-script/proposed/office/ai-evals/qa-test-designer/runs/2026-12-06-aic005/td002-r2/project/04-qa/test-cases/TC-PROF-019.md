# TC-PROF-019 — Email hợp lệ có dấu `+` và dấu chấm được chấp nhận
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
- Họ tên: `Lê Minh Khoa`; Email: `qa.user+01@example.com`; Mật khẩu: `Qa-Seed#2026`
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập Email `qa.user+01@example.com`, Họ tên, Mật khẩu | Ô Email hiển thị đúng giá trị; không có lỗi |
| 2 | Bấm "Lưu" | Hiện "Đã lưu hồ sơ" |
| 3 | Tải lại trang | Email hiển thị `qa.user+01@example.com` |

## Ghi chú
Khôi phục Email `qa.cust01@example.com` sau khi chạy.
