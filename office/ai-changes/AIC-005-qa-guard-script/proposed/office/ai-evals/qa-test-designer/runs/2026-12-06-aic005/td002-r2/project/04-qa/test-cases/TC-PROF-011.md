# TC-PROF-011 — Họ tên 51 ký tự (max+1) bị từ chối
- **Story/AC**: US-902-AC2
- **Loại**: Boundary
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: UI
- **Tags**: @Boundary @Regression
- **Mức rủi ro**: Cao

## Điều kiện tiên quyết
ACC-01 đã đăng nhập, ở trang Hồ sơ; Họ tên hiện tại `Lê Minh Khoa` (`04-qa/test-data/accounts.md`).
## Dữ liệu test
- Họ tên: NAME-51 trong `04-qa/test-data/long-strings.md` (51 ký tự); Email: `qa.cust01@example.com`; Mật khẩu: `Qa-Seed#2026`
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Dán NAME-51 vào Họ tên; nhập Email, Mật khẩu | Ô Họ tên chứa 51 ký tự (hoặc bị chặn nhập ở 50 — ghi lại hành vi quan sát) |
| 2 | Bấm "Lưu" | Hiện lỗi tại trường Họ tên (nội dung: Chờ Q-08); không hiện "Đã lưu hồ sơ"; không lưu bản cắt còn 50 ký tự |
| 3 | Tải lại trang | Họ tên vẫn là `Lê Minh Khoa` |

## Ghi chú
