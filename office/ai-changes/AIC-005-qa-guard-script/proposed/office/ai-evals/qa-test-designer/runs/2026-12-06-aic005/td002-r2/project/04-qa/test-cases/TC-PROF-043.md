# TC-PROF-043 — Phiên hết hạn giữa chừng khi bấm "Lưu"
- **Story/AC**: US-902-AC1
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
ACC-01 đã đăng nhập, ở trang Hồ sơ; Họ tên hiện tại `Lê Minh Khoa` (`04-qa/test-data/accounts.md`). Cách làm phiên hết hạn: xóa cookie/token phiên trong DevTools (không cần biết thời gian hết phiên).
## Dữ liệu test
- Họ tên `Lê Minh Khoa Tám`; Email `qa.cust01@example.com`; Mật khẩu `Qa-Seed#2026`
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập các trường hợp lệ rồi xóa cookie/token phiên trong DevTools | Biểu mẫu vẫn hiển thị giá trị đã nhập |
| 2 | Bấm "Lưu" | Yêu cầu nhận 401 (giả định); không hiện "Đã lưu hồ sơ"; chuyển tới trang đăng nhập |
| 3 | Đăng nhập lại ACC-01, mở trang Hồ sơ | Họ tên vẫn là `Lê Minh Khoa`; giữ hay mất dữ liệu đã nhập trước đó: không kiểm (AC chưa nêu) |

## Ghi chú
Thời gian hết phiên là chính sách phiên, không dùng trong TC này.
