# TC-PRO-040 — Mật khẩu hiện tại được che và không lộ ra URL hay thông báo lỗi
- **Story/AC**: US-902-AC1
- **Loại**: Security
- **Ưu tiên**: P2
- **Ứng viên automation**: Một phần
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Một phần
- **Loại automation**: UI
- **Tags**: @Security, @Regression
- **Mức rủi ro**: Trung bình

## Điều kiện tiên quyết
- Như TC-PRO-001; mở DevTools tab Network.
## Dữ liệu test
- Họ tên `Le An`; Email `qa.user01@example.com`; Mật khẩu `Seed#902-ok` và mật khẩu sai `Sai#001`.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Gõ `Seed#902-ok` vào Mật khẩu hiện tại | Ô hiển thị dạng che (dấu chấm), thuộc tính input là `type="password"` |
| 2 | Bấm "Lưu", xem request trong Network | Request `PUT /api/profile (giả định)` không chứa `Seed#902-ok` trong URL hay query string |
| 3 | Gõ `Sai#001`, bấm "Lưu", đọc thông báo lỗi và thanh địa chỉ | Thông báo lỗi và URL không chứa `Sai#001` hay `Seed#902-ok` |

## Ghi chú
- Chỉ quan sát hành vi giao diện thông thường, không phải kiểm thử khai thác. Phần kiểm log phía server làm tay (một phần).
