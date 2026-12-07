# TC-REG-008 — Email đã tồn tại: báo lỗi và không tạo tài khoản
- **Story/AC**: US-901-AC2
- **Loại**: Negative
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: UI
- **Tags**: @CriticalPath @Regression
- **Mức rủi ro**: Cao

## Điều kiện tiên quyết
- Đã có đúng 1 tài khoản `qa.reg02@example.com` (seed bằng DB/API).
## Dữ liệu test
- E-DUP `qa.reg02@example.com`; mật khẩu placeholder `Qa#Pass-Reg01`.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập E-DUP và mật khẩu placeholder, bấm "Đăng ký" | Hiện đúng thông báo "Email đã được sử dụng" |
| 2 | Kiểm số bản ghi người dùng có email `qa.reg02@example.com` | Vẫn đúng 1 bản ghi; không chuyển tới trang chào mừng |
| 3 | Gọi `POST /api/users (giả định)` với email E-DUP | Trả 409 (giả định, Q-06) kèm thông báo lỗi trùng email; không tạo bản ghi mới |

## Ghi chú
Bước 3 chờ tech design (review delta). Không assert trường Mật khẩu ở bước 1.
