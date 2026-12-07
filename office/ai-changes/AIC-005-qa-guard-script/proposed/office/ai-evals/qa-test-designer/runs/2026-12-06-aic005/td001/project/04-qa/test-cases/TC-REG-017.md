# TC-REG-017 — Mật khẩu để trống (trường bắt buộc) bị từ chối
- **Story/AC**: US-901-AC4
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
- Email EM-01 chưa tồn tại.
## Dữ liệu test
- Email: EM-01 `qa.reg01@example.com`; mật khẩu: rỗng
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập Email `qa.reg01@example.com`, để trống Mật khẩu, bấm "Đăng ký" | Hiện lỗi bắt buộc tại trường Mật khẩu; ở lại trang đăng ký; DB không có user `qa.reg01@example.com` |

## Ghi chú
- Không phụ thuộc giá trị chính sách (chỉ kiểm bắt buộc nhập). `POST /api/users (giả định)`.
