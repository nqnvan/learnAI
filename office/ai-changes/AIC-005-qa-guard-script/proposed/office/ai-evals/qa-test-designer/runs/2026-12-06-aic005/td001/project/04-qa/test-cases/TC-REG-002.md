# TC-REG-002 — Đăng ký thành công khi bỏ trống ảnh đại diện (trường tùy chọn)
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
- Email EM-02 chưa tồn tại. Mật khẩu hợp lệ: Chờ Q-01 (chỉ bước chuẩn bị).
## Dữ liệu test
- Email: EM-02 `qa.reg02@example.com`; ảnh: không chọn; mật khẩu: Chờ Q-01
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Mở trang đăng ký, nhập Email `qa.reg02@example.com` và mật khẩu hợp lệ (Chờ Q-01) | Không có lỗi ở Email và Mật khẩu |
| 2 | Không chọn ảnh, bấm "Đăng ký" | Chuyển tới trang chào mừng; DB có 1 user `qa.reg02@example.com` với avatar rỗng; không có lỗi tại trường ảnh |

## Ghi chú
- `POST /api/users (giả định)`.
