# TC-REG-021 — Mật khẩu thiếu từng thành phần bắt buộc của chính sách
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
- Danh sách thành phần bắt buộc (chữ hoa, chữ thường, số, ký tự đặc biệt, khoảng trắng): Chờ Q-01
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Với mỗi thành phần X mà chính sách yêu cầu, nhập mật khẩu thiếu đúng X, bấm "Đăng ký" | Chờ Q-01 (một bước riêng cho từng thành phần sau khi chính sách chốt) |

## Ghi chú
- Draft (Blocked) do Q-01 (Chặn = Có). Sẽ tách bước theo từng thành phần khi Q-01 chốt.
