# TC-PROF-049 — Mật khẩu hiện tại không xuất hiện trong URL, phản hồi và thông báo lỗi
- **Story/AC**: US-902-AC1
- **Loại**: Negative
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Một phần (kiểm URL/phản hồi tự động hóa được; xem log máy chủ kiểm tay)
- **Loại automation**: API
- **Tags**: @Security @Regression
- **Mức rủi ro**: Cao

## Điều kiện tiên quyết
ACC-01 đã đăng nhập, ở trang Hồ sơ; DevTools tab Network mở (`04-qa/test-data/accounts.md`).
## Dữ liệu test
- Họ tên `Lê Minh Khoa`; Email `qa.cust01@example.com`; Mật khẩu: lần 1 đúng `Qa-Seed#2026`; lần 2 sai `Sai-Pass#0000`
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập mật khẩu đúng, bấm "Lưu"; xem yêu cầu trong Network | URL yêu cầu không chứa `Qa-Seed#2026` (không có trong query string); mật khẩu chỉ ở body; body phản hồi không chứa `Qa-Seed#2026` |
| 2 | Nhập mật khẩu sai `Sai-Pass#0000`, bấm "Lưu" (một lần, không chạm giới hạn khóa) | Thông báo lỗi và body phản hồi không chứa `Sai-Pass#0000` hay `Qa-Seed#2026` |
| 3 | Xem trường Mật khẩu hiện tại trên giao diện | Hiển thị dạng che (dấu chấm), không là chữ rõ |

## Ghi chú
Bước 2 chỉ nhập sai một lần; vẫn đảm bảo không chạm ngưỡng khóa N (Q-01) với ACC-01 mới. Kiểm log máy chủ không chứa mật khẩu: kiểm tay khi có quyền truy cập log.
