# TC-REG-023 — Email trùng nhưng khác hoa/thường
- **Story/AC**: US-901-AC2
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
- Tài khoản `qa.exist01@example.com` đã tồn tại; ghi lại tổng số người dùng N; PW_VALID (Chờ Q-01; bước chuẩn bị).
## Dữ liệu test
- Email `QA.Exist01@Example.COM`.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập email trên và PW_VALID, bấm "Đăng ký" | Chờ Q-02 (đề xuất A-02: hiện "Email đã được sử dụng", không chuyển trang) |
| 2 | Đếm tổng số người dùng | Chờ Q-02 (đề xuất A-02: vẫn bằng N) |

## Ghi chú
- Phụ thuộc Q-02.
