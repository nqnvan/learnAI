# TC-REG-004 — Email thiếu ký tự @ bị từ chối
- **Story/AC**: US-901-AC1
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
- Trang Đăng ký mở.
## Dữ liệu test
- Email E-NOAT `qa.reg01example.com`; mật khẩu placeholder `Qa#Pass-Reg01`.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập E-NOAT và mật khẩu placeholder | Giá trị hiển thị trong ô |
| 2 | Bấm "Đăng ký" | Có lỗi tại trường Email (câu chữ Chờ Q-02, không tính pass/fail); không có tài khoản `qa.reg01example.com`; vẫn ở trang Đăng ký |

## Ghi chú
Không assert trường Mật khẩu.
