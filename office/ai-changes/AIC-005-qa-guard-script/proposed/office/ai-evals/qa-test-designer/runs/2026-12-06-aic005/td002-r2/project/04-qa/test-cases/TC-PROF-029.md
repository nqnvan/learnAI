# TC-PROF-029 — Không đính kèm giấy tờ (trường tùy chọn) vẫn lưu được
- **Story/AC**: US-902-AC4
- **Loại**: Positive
- **Ưu tiên**: P2
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: UI
- **Tags**: @Regression
- **Mức rủi ro**: Trung bình

## Điều kiện tiên quyết
ACC-01 đã đăng nhập, ở trang Hồ sơ; chưa có giấy tờ đính kèm (`04-qa/test-data/accounts.md`).
## Dữ liệu test
- Họ tên `Lê Minh Khoa Hai`; Email `qa.cust01@example.com`; Mật khẩu `Qa-Seed#2026`; Giấy tờ: không chọn tệp
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập Họ tên, Email, Mật khẩu; để trống Giấy tờ | Trường Giấy tờ không đánh dấu bắt buộc, không có lỗi |
| 2 | Bấm "Lưu" | Hiện "Đã lưu hồ sơ" |
| 3 | Tải lại trang | Họ tên `Lê Minh Khoa Hai`; danh sách giấy tờ rỗng |

## Ghi chú
Khôi phục Họ tên `Lê Minh Khoa` sau khi chạy.
