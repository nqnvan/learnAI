# TC-REG-021 — Email có khoảng trắng đầu/cuối
- **Story/AC**: US-901-AC1 (ràng buộc trường Email)
- **Loại**: Boundary
- **Ưu tiên**: P3
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: UI
- **Tags**: @Boundary @Regression
- **Mức rủi ro**: Thấp

## Điều kiện tiên quyết
- Trang Đăng ký mở; chưa có tài khoản `qa.new021@example.com`; PW_VALID (Chờ Q-01; bước chuẩn bị).
## Dữ liệu test
- Email `  qa.new021@example.com  ` (2 dấu cách đầu, 2 dấu cách cuối).
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập email trên và PW_VALID, bấm "Đăng ký" | Chờ Q-02 (đề xuất A-02: trim, tài khoản tạo, chuyển trang chào mừng) |
| 2 | Truy vấn người dùng | Chờ Q-02 (đề xuất A-02: email lưu là `qa.new021@example.com`, không còn dấu cách) |

## Ghi chú
- Phụ thuộc Q-02.
