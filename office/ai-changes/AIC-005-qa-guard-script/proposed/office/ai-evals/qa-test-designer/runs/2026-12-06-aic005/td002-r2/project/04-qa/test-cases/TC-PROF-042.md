# TC-PROF-042 — Mất mạng khi bấm "Lưu"
- **Story/AC**: US-902-AC1
- **Loại**: Negative
- **Ưu tiên**: P2
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Một phần (tự động hóa được bước 1-3 bằng giả lập offline; quan sát giao diện không treo kiểm tay)
- **Loại automation**: UI
- **Tags**: @Regression
- **Mức rủi ro**: Trung bình

## Điều kiện tiên quyết
ACC-01 đã đăng nhập, ở trang Hồ sơ; Họ tên hiện tại `Lê Minh Khoa` (`04-qa/test-data/accounts.md`).
## Dữ liệu test
- Họ tên `Lê Minh Khoa Bảy`; Email `qa.cust01@example.com`; Mật khẩu `Qa-Seed#2026`
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập các trường hợp lệ; DevTools > Network > chọn "Offline" | Biểu mẫu vẫn giữ giá trị đã nhập |
| 2 | Bấm "Lưu" | Hiện thông báo lỗi kết nối (nội dung: Chờ Q-08); không hiện "Đã lưu hồ sơ"; giao diện không treo, nút "Lưu" dùng lại được |
| 3 | Chọn lại "No throttling", bấm "Lưu" lần nữa | Hiện "Đã lưu hồ sơ"; tải lại trang thấy Họ tên `Lê Minh Khoa Bảy` (chỉ một lần cập nhật, không lỗi trùng) |

## Ghi chú
Khôi phục Họ tên sau khi chạy.
