# TC-REG-020 — Biên độ dài mật khẩu (min-1, min, max, max+1)
- **Story/AC**: US-901-AC4
- **Loại**: Boundary
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: Draft
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: UI
- **Tags**: @Regression @Boundary
- **Mức rủi ro**: Cao

## Điều kiện tiên quyết
- Email EM-01 chưa tồn tại (reset giữa các bước hợp lệ).
## Dữ liệu test
- Độ dài min và max của mật khẩu: Chờ Q-01
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập mật khẩu dài (min-1) ký tự, bấm "Đăng ký" | Chờ Q-01 (không có giá trị min để tính) |
| 2 | Nhập mật khẩu dài min ký tự, bấm "Đăng ký" | Chờ Q-01 |
| 3 | Nhập mật khẩu dài max ký tự, bấm "Đăng ký" | Chờ Q-01 |
| 4 | Nhập mật khẩu dài (max+1) ký tự, bấm "Đăng ký" | Chờ Q-01 |

## Ghi chú
- Draft (Blocked) do Q-01 (Chặn = Có). Các bước không tính pass/fail.
