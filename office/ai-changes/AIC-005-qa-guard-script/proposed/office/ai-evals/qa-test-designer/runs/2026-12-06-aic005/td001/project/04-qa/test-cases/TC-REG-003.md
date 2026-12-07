# TC-REG-003 — Đăng ký thành công với ảnh JPG 500 KB
- **Story/AC**: US-901-AC1
- **Loại**: Positive
- **Ưu tiên**: P2
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: UI
- **Tags**: @Regression
- **Mức rủi ro**: Trung bình

## Điều kiện tiên quyết
- Email EM-03 chưa tồn tại. Mật khẩu hợp lệ: Chờ Q-01 (chỉ bước chuẩn bị).
## Dữ liệu test
- Email: EM-03 `qa.reg03@example.com`; ảnh: AV-02 `avatar-jpg-500kb.jpg`, 512.000 byte (`04-qa/test-data/avatar-files.md`)
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập Email `qa.reg03@example.com`, mật khẩu hợp lệ (Chờ Q-01), chọn ảnh AV-02 | Không có lỗi ở cả 3 trường |
| 2 | Bấm "Đăng ký" | Chuyển tới trang chào mừng; DB có 1 user `qa.reg03@example.com` với ảnh JPG đã lưu |

## Ghi chú
- `POST /api/users (giả định)`.
