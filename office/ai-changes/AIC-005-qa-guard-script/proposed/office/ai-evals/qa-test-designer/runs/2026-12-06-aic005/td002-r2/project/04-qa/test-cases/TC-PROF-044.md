# TC-PROF-044 — Hai tab cùng sửa hồ sơ của một tài khoản
- **Story/AC**: US-902-AC1
- **Loại**: Negative
- **Ưu tiên**: P2
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Một phần (bước 1-4 tự động hóa được bằng hai browser context; đánh giá thông báo xung đột kiểm tay khi Q-07 chốt)
- **Loại automation**: UI
- **Tags**: @Regression
- **Mức rủi ro**: Trung bình

## Điều kiện tiên quyết
ACC-01 đăng nhập trên hai tab A và B, cùng ở trang Hồ sơ; Họ tên ban đầu `Lê Minh Khoa` (`04-qa/test-data/accounts.md`).
## Dữ liệu test
- Tab A: Họ tên `Lê Minh Khoa A`; Tab B: Họ tên `Lê Minh Khoa B`; Email `qa.cust01@example.com`; Mật khẩu `Qa-Seed#2026`
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Tab A: nhập Họ tên `Lê Minh Khoa A`, Mật khẩu; bấm "Lưu" | Hiện "Đã lưu hồ sơ" |
| 2 | Tab B (chưa tải lại): nhập Họ tên `Lê Minh Khoa B`, Mật khẩu; bấm "Lưu" | Chờ Q-07 (đề xuất A-05: hiện "Đã lưu hồ sơ", lưu sau thắng); không được có lỗi 5xx |
| 3 | Tải lại trang ở tab A | Chờ Q-07 (đề xuất: Họ tên `Lê Minh Khoa B`) |
| 4 | Gọi `GET /api/profile (giả định)` | 200; Email vẫn `qa.cust01@example.com`; không có trường nào bị mất giá trị ngoài Họ tên |

## Ghi chú
Phụ thuộc Q-07 (Chặn = Không). Khôi phục Họ tên sau khi chạy.
