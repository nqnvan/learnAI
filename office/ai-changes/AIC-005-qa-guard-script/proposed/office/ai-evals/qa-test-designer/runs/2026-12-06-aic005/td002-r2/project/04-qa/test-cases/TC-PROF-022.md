# TC-PROF-022 — Email thiếu domain/TLD bị từ chối
- **Story/AC**: US-902-AC3
- **Loại**: Negative
- **Ưu tiên**: P2
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: UI
- **Tags**: @Regression
- **Mức rủi ro**: Trung bình

## Điều kiện tiên quyết
ACC-01 đã đăng nhập, ở trang Hồ sơ; Email hiện tại `qa.cust01@example.com` (`04-qa/test-data/accounts.md`).
## Dữ liệu test
- Họ tên: `Lê Minh Khoa`; Mật khẩu: `Qa-Seed#2026`; Email lần lượt: `qa@` rồi `qa@example`
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập Email `qa@`; bấm "Lưu" | Hiện lỗi tại trường Email (nội dung: Chờ Q-08); không hiện "Đã lưu hồ sơ" |
| 2 | Nhập Email `qa@example`; bấm "Lưu" | Hiện lỗi tại trường Email (nội dung: Chờ Q-08); không hiện "Đã lưu hồ sơ" |
| 3 | Tải lại trang | Email vẫn là `qa.cust01@example.com` |

## Ghi chú
