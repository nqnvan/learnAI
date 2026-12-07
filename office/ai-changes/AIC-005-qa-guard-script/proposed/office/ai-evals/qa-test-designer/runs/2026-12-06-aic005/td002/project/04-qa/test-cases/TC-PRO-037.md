# TC-PRO-037 — Hủy tải tệp giữa chừng
- **Story/AC**: US-902-AC4
- **Loại**: Negative
- **Ưu tiên**: P3
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Một phần
- **Loại automation**: UI
- **Tags**: @Regression
- **Mức rủi ro**: Thấp

## Điều kiện tiên quyết
- Như TC-PRO-001; tệp F-11 đã tạo theo `04-qa/test-data/upload-files.md`; DevTools giả lập mạng "Slow 3G" để tải kéo dài.
## Dữ liệu test
- F-11 `lon-4-9mb.jpg` (5.138.022 byte); Họ tên `Le An`; Email `qa.user01@example.com`; Mật khẩu `Seed#902-ok`.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Bật Slow 3G, chọn F-11 | Thanh tiến trình hiển thị, chưa hoàn tất |
| 2 | Bấm nút hủy/xóa tệp khi tiến trình đang chạy (nút do UI cung cấp, tên chốt khi có thiết kế) | Tiến trình dừng, trường Giấy tờ trống, không có tệp F-11 trong danh sách đính kèm |
| 3 | Tắt giả lập mạng, nhập các trường khác, bấm "Lưu" | Hiện "Đã lưu hồ sơ"; không có tệp đính kèm |
| 4 | Tải lại trang | Hồ sơ không có tệp F-11 (không có tệp dở dang) |

## Ghi chú
- Một phần: giả lập mạng và hủy đúng thời điểm làm tay. Tên nút hủy chờ thiết kế UI.
