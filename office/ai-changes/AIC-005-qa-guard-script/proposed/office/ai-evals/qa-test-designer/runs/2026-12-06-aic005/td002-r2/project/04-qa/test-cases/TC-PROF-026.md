# TC-PROF-026 — Email 101 ký tự (max+1) bị từ chối
- **Story/AC**: US-902-AC3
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
ACC-01 đã đăng nhập, ở trang Hồ sơ; Email hiện tại `qa.cust01@example.com` (`04-qa/test-data/accounts.md`).
## Dữ liệu test
- Họ tên: `Lê Minh Khoa`; Email: EMAIL-101 trong `04-qa/test-data/long-strings.md` (101 ký tự); Mật khẩu: `Qa-Seed#2026`
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Dán EMAIL-101 vào Email; nhập Họ tên, Mật khẩu | Ô Email chứa 101 ký tự (hoặc bị chặn nhập ở 100 — ghi lại hành vi quan sát) |
| 2 | Bấm "Lưu" | Hiện lỗi tại trường Email (nội dung: Chờ Q-08); không hiện "Đã lưu hồ sơ"; không lưu bản cắt còn 100 ký tự |
| 3 | Tải lại trang | Email vẫn là `qa.cust01@example.com` |

## Ghi chú
