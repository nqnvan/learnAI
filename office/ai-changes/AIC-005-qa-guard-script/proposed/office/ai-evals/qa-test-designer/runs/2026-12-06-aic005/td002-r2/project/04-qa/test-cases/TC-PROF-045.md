# TC-PROF-045 — Điều hướng bằng bàn phím trên biểu mẫu hồ sơ
- **Story/AC**: US-902-AC2
- **Loại**: UI
- **Ưu tiên**: P3
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Một phần (thứ tự Tab, Enter, focus tự động tự động hóa được; viền focus nhìn thấy được kiểm tay)
- **Loại automation**: UI
- **Tags**: @Regression
- **Mức rủi ro**: Thấp

## Điều kiện tiên quyết
ACC-01 đã đăng nhập, ở trang Hồ sơ (`04-qa/test-data/accounts.md`); chỉ dùng bàn phím từ bước 1.
## Dữ liệu test
- Họ tên: (xóa rỗng); Email `qa.cust01@example.com`; Mật khẩu `Qa-Seed#2026`
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhấn Tab từ đầu trang | Focus đi lần lượt: Họ tên, Email, Giấy tờ, Mật khẩu hiện tại, nút "Lưu"; mỗi phần tử có viền focus nhìn thấy được |
| 2 | Tại Họ tên để rỗng, nhập Email, Mật khẩu bằng bàn phím, nhấn Enter ở ô Mật khẩu | Biểu mẫu được gửi như bấm "Lưu"; hiện lỗi tại trường Họ tên (nội dung: Chờ Q-08) |
| 3 | Quan sát vị trí focus sau lỗi | Focus chuyển vào trường Họ tên đang lỗi |
| 4 | Shift+Tab từ nút "Lưu" | Focus lùi về Mật khẩu hiện tại |

## Ghi chú
