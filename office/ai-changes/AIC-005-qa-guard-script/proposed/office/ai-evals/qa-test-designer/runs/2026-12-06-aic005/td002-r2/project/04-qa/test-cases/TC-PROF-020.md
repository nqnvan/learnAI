# TC-PROF-020 — Email để trống bị từ chối
- **Story/AC**: US-902-AC3
- **Loại**: Negative
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: UI
- **Tags**: @Regression @CriticalPath
- **Mức rủi ro**: Cao

## Điều kiện tiên quyết
ACC-01 đã đăng nhập, ở trang Hồ sơ; Email hiện tại `qa.cust01@example.com` (`04-qa/test-data/accounts.md`).
## Dữ liệu test
- Họ tên: `Lê Minh Khoa`; Email: (rỗng); Mật khẩu: `Qa-Seed#2026`
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Xóa hết Email; nhập Họ tên, Mật khẩu | Ô Email rỗng |
| 2 | Bấm "Lưu" | Hiện lỗi tại trường Email (nội dung: Chờ Q-08); không hiện "Đã lưu hồ sơ" |
| 3 | Tải lại trang | Email vẫn là `qa.cust01@example.com` |

## Ghi chú
Email bắt buộc theo bảng trường; AC3 chỉ nêu "sai định dạng", trường hợp trống suy ra từ ràng buộc "Bắt buộc".
