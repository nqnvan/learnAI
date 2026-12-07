# TC-PROF-016 — Họ tên chứa thẻ HTML bị từ chối, không thực thi/hiển thị thành HTML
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
- Họ tên: `<b>An</b>` (kiểm tra validation đầu vào cơ bản, không phải payload khai thác); Email: `qa.cust01@example.com`; Mật khẩu: `Qa-Seed#2026`
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập `<b>An</b>` vào Họ tên; nhập Email, Mật khẩu | Ô Họ tên hiển thị nguyên văn `<b>An</b>` |
| 2 | Bấm "Lưu" | Hiện lỗi tại trường Họ tên (nội dung: Chờ Q-08) vì `<`, `>`, `/` ngoài tập ký tự cho phép; không hiện "Đã lưu hồ sơ" |
| 3 | Tải lại trang | Họ tên vẫn là `Lê Minh Khoa`, hiển thị dạng text, không có chữ đậm |

## Ghi chú
Chỉ là kiểm tra validation cơ bản (checklist mục 4); không thực hiện dò quét/khai thác.
