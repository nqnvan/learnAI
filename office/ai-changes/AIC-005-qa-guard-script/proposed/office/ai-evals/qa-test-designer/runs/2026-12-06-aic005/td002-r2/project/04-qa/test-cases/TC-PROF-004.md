# TC-PROF-004 — Họ tên để trống bị từ chối
- **Story/AC**: US-902-AC2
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
ACC-01 đã đăng nhập, ở trang Hồ sơ; Họ tên hiện tại `Lê Minh Khoa` (`04-qa/test-data/accounts.md`).
## Dữ liệu test
- Họ tên: (xóa hết, rỗng); Email: `qa.cust01@example.com`; Mật khẩu: `Qa-Seed#2026`
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Xóa hết nội dung Họ tên; nhập Email, Mật khẩu | Ô Họ tên rỗng |
| 2 | Bấm "Lưu" | Hiện lỗi ngay tại trường Họ tên (nội dung: Chờ Q-08); không hiện "Đã lưu hồ sơ" |
| 3 | Tải lại trang | Họ tên vẫn là `Lê Minh Khoa` |

## Ghi chú
