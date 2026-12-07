# TC-REG-003 — Email 101 ký tự bị từ chối (vượt biên)
- **Story/AC**: US-901-AC1
- **Loại**: Boundary
- **Ưu tiên**: P2
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: UI
- **Tags**: @Boundary @Regression
- **Mức rủi ro**: Trung bình

## Điều kiện tiên quyết
- Trang Đăng ký mở; chưa có tài khoản với E-MAX1.
## Dữ liệu test
- Email E-MAX1 (101 ký tự, `04-qa/test-data/email-strings.md`); mật khẩu placeholder `Qa#Pass-Reg01` (chỉ assert trường Email); không chọn ảnh.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập E-MAX1 vào Email, mật khẩu placeholder | Ô Email chặn nhập ở 100 ký tự (còn 100) hoặc giữ 101 ký tự để bước 2 báo lỗi |
| 2 | Bấm "Đăng ký" | Có lỗi hiển thị tại trường Email (câu chữ: Chờ Q-02, không tính pass/fail); không có tài khoản nào với E-MAX1 hoặc bản cắt 100 ký tự của nó; không chuyển trang |

## Ghi chú
Câu chữ lỗi chờ Q-02 (không chặn). Không assert trạng thái trường Mật khẩu.
