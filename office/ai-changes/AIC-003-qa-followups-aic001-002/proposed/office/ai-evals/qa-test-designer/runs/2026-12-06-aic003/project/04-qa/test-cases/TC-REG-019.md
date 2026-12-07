# TC-REG-019 — Mật khẩu không xuất hiện trong URL, phản hồi lỗi hay log trình duyệt
- **Story/AC**: US-901-AC4
- **Loại**: UI
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: UI
- **Tags**: @Regression @Security
- **Mức rủi ro**: Cao

## Điều kiện tiên quyết
- Email `qa.reg02@example.com` đã tồn tại (để nhận lỗi trùng); DevTools Network/Console mở.
## Dữ liệu test
- Email E-DUP `qa.reg02@example.com`; mật khẩu placeholder `Qa#Pass-Reg01`.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập email, mật khẩu placeholder, bấm "Đăng ký" (nhận lỗi trùng email) | Thanh địa chỉ không chứa `Qa#Pass-Reg01` hay `Qa%23Pass-Reg01` |
| 2 | Xem request `POST /api/users (giả định)` trong Network | Mật khẩu nằm trong body, không nằm trong query string; phương thức POST |
| 3 | Xem body phản hồi và Console | Không chứa chuỗi `Qa#Pass-Reg01`; ô Mật khẩu vẫn che ký tự |

## Ghi chú
Chỉ kiểm quan sát thông thường, không dò quét/khai thác.
