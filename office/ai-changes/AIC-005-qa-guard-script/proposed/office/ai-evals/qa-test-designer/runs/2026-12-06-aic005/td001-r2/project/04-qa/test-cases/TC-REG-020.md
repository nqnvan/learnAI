# TC-REG-020 — Email có dấu chấm ở đầu hoặc liền nhau trong phần trước @
- **Story/AC**: US-901-AC1 (ràng buộc trường Email: định dạng)
- **Loại**: Negative
- **Ưu tiên**: P3
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: UI
- **Tags**: @Regression
- **Mức rủi ro**: Thấp

## Điều kiện tiên quyết
- Trang Đăng ký mở; PW_VALID (Chờ Q-01; bước chuẩn bị).
## Dữ liệu test
- Email `.qa@example.com`, `qa..user@example.com`, `qa.@example.com`.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập `.qa@example.com`, PW_VALID, bấm "Đăng ký" | Lỗi tại trường Email (Chờ Q-03); không chuyển trang |
| 2 | Xóa, nhập `qa..user@example.com`, bấm "Đăng ký" | Lỗi tại trường Email (Chờ Q-03); không chuyển trang |
| 3 | Xóa, nhập `qa.@example.com`, bấm "Đăng ký" | Lỗi tại trường Email (Chờ Q-03); không chuyển trang |

## Ghi chú
- Q-03.
