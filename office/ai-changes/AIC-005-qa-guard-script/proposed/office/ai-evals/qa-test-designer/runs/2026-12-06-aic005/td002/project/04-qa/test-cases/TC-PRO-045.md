# TC-PRO-045 — Mất mạng đúng lúc bấm "Lưu"
- **Story/AC**: US-902-AC1
- **Loại**: Negative
- **Ưu tiên**: P2
- **Ứng viên automation**: Một phần
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Một phần
- **Loại automation**: UI
- **Tags**: @Regression
- **Mức rủi ro**: Trung bình

## Điều kiện tiên quyết
- Như TC-PRO-001; DevTools tab Network mở.
## Dữ liệu test
- Họ tên `Le An`; Email `qa.user01@example.com`; Mật khẩu `Seed#902-ok`.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập đủ dữ liệu hợp lệ, chuyển Network sang "Offline" | Không có lỗi tại trường |
| 2 | Bấm "Lưu" | Hiện thông báo lỗi mạng rõ ràng; không hiện "Đã lưu hồ sơ"; giao diện không treo (các trường vẫn nhập được) |
| 3 | Chuyển Network về "No throttling", bấm "Lưu" lại | Hiện "Đã lưu hồ sơ"; lịch sử cập nhật hồ sơ có đúng 1 bản ghi mới (không trùng) |

## Ghi chú
- Nội dung thông báo lỗi mạng và timeout/retry chưa có trong AC: chỉ kiểm có thông báo và không trùng bản ghi (Q-10). Một phần: bật/tắt offline làm tay.
