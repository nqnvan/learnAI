# TC-PROF-015 — Họ tên chứa chữ số bị từ chối (ngoài tập ký tự cho phép)
- **Story/AC**: US-902-AC2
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
ACC-01 đã đăng nhập, ở trang Hồ sơ; Họ tên hiện tại `Lê Minh Khoa` (`04-qa/test-data/accounts.md`).
## Dữ liệu test
- Họ tên: `An123`; Email: `qa.cust01@example.com`; Mật khẩu: `Qa-Seed#2026`
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập `An123` vào Họ tên; nhập Email, Mật khẩu | Ô Họ tên hiển thị `An123` |
| 2 | Bấm "Lưu" | Hiện lỗi tại trường Họ tên (nội dung: Chờ Q-08); không hiện "Đã lưu hồ sơ" |
| 3 | Tải lại trang | Họ tên vẫn là `Lê Minh Khoa` |

## Ghi chú
Suy ra từ ràng buộc "chỉ cho phép chữ tiếng Việt có dấu, khoảng trắng, `'`, `-`" của trường Họ tên; AC2 không liệt kê riêng trường hợp này, nội dung thông báo chờ Q-08.
