# TC-REG-013 — Ảnh PNG 2 MB + 1 byte (2.097.153 byte) bị từ chối
- **Story/AC**: US-901-AC3
- **Loại**: Boundary
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: UI
- **Tags**: @Boundary @Regression
- **Mức rủi ro**: Cao

## Điều kiện tiên quyết
- Email `qa.reg13@example.com` chưa có tài khoản. File F-PNG2M1 đã sinh, kiểm đúng 2.097.153 byte.
## Dữ liệu test
- Email `qa.reg13@example.com`; mật khẩu placeholder `Qa#Pass-Reg01`; ảnh F-PNG2M1 `avatar-2mb-plus1.png` (`04-qa/test-data/avatar-files.md`).
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập email, mật khẩu placeholder, chọn `avatar-2mb-plus1.png` | File được chọn hoặc bị chặn ngay (một trong hai; ghi lại hành vi thực tế) |
| 2 | Bấm "Đăng ký" | Có lỗi tại trường ảnh (câu chữ Chờ Q-02); không tồn tại tài khoản `qa.reg13@example.com`; không chuyển trang |
| 3 | `POST /api/users (giả định)` với cùng file qua API | Trả 4xx (giả định 422, Q-06), không phải 5xx; không tạo bản ghi |

## Ghi chú
Biên theo giả định 2 MiB (Q-04). Bước 3 chờ tech design.
