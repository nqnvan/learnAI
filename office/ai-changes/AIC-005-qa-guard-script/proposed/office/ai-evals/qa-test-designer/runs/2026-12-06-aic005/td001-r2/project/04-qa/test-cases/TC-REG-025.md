# TC-REG-025 — Email chứa thẻ HTML bị từ chối, không hiển thị như mã
- **Story/AC**: US-901-AC1 (ràng buộc trường Email: định dạng)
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
- Trang Đăng ký mở; PW_VALID (Chờ Q-01; bước chuẩn bị).
## Dữ liệu test
- Email `<b>qa</b>@example.com` (kiểm validation đầu vào cơ bản, không phải kiểm thử khai thác).
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập email trên và PW_VALID, bấm "Đăng ký" | Lỗi tại trường Email (Chờ Q-03); không chuyển trang |
| 2 | Quan sát vùng thông báo lỗi và giá trị còn lại trong ô | Chuỗi `<b>qa</b>` hiển thị dạng văn bản, không in đậm, không có thẻ HTML được dựng |
| 3 | Truy vấn người dùng theo email trên | 0 bản ghi |

## Ghi chú
- Q-03. Không có payload tấn công; mức validation cơ bản.
