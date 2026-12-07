# TC-PROF-024 — Email có dấu chấm đầu hoặc chấm liền nhau bị từ chối
- **Story/AC**: US-902-AC3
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
ACC-01 đã đăng nhập, ở trang Hồ sơ; Email hiện tại `qa.cust01@example.com` (`04-qa/test-data/accounts.md`).
## Dữ liệu test
- Họ tên: `Lê Minh Khoa`; Mật khẩu: `Qa-Seed#2026`; Email lần lượt: `.qa@example.com` rồi `qa..user@example.com`
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập Email `.qa@example.com`; bấm "Lưu" | Hiện lỗi tại trường Email (nội dung: Chờ Q-08); không hiện "Đã lưu hồ sơ" |
| 2 | Nhập Email `qa..user@example.com`; bấm "Lưu" | Hiện lỗi tại trường Email (nội dung: Chờ Q-08); không hiện "Đã lưu hồ sơ" |
| 3 | Tải lại trang | Email vẫn là `qa.cust01@example.com` |

## Ghi chú
