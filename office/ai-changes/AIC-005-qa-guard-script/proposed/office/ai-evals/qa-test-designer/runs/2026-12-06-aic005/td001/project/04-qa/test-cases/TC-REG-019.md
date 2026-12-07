# TC-REG-019 — Mật khẩu không đạt chính sách bị từ chối tại trường mật khẩu
- **Story/AC**: US-901-AC4
- **Loại**: Negative
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: Draft
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: UI
- **Tags**: @Regression
- **Mức rủi ro**: Cao

## Điều kiện tiên quyết
- Email EM-01 chưa tồn tại.
## Dữ liệu test
- Email: EM-01 `qa.reg01@example.com`; mật khẩu vi phạm chính sách: Chờ Q-01
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập Email `qa.reg01@example.com`, nhập mật khẩu vi phạm chính sách (Chờ Q-01), bấm "Đăng ký" | Hiện lỗi tại trường Mật khẩu; thông điệp và điều kiện vi phạm: Chờ Q-01; không tạo tài khoản |

## Ghi chú
- Draft (Blocked): kết quả mong đợi phụ thuộc Q-01 (Chặn = Có). Báo qa-lead. Không tự đặt giá trị chính sách.
