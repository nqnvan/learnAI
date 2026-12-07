# TC-REG-014 — Ảnh GIF thật bị từ chối (sai định dạng)
- **Story/AC**: US-901-AC3
- **Loại**: Negative
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: UI
- **Tags**: @Regression
- **Mức rủi ro**: Cao

## Điều kiện tiên quyết
- Email `qa.reg14@example.com` chưa có tài khoản.
## Dữ liệu test
- Email `qa.reg14@example.com`; mật khẩu placeholder `Qa#Pass-Reg01`; ảnh F-GIF `avatar.gif` (50.000 byte, `04-qa/test-data/avatar-files.md`).
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập email, mật khẩu placeholder, chọn `avatar.gif`, bấm "Đăng ký" | Có lỗi tại trường ảnh (chỉ chấp nhận JPG/PNG; câu chữ Chờ Q-02); không tồn tại tài khoản `qa.reg14@example.com`; không chuyển trang |

## Ghi chú
Không assert trường Mật khẩu.
