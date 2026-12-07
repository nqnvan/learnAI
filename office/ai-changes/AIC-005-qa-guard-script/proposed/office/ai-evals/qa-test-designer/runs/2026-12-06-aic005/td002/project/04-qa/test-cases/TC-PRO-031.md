# TC-PRO-031 — Tệp thực thi đổi đuôi thành `.jpg` bị từ chối theo nội dung
- **Story/AC**: US-902-AC4
- **Loại**: Negative
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Một phần
- **Loại automation**: UI
- **Tags**: @Regression
- **Mức rủi ro**: Cao

## Điều kiện tiên quyết
- Như TC-PRO-001; tệp F-05 `fake.jpg` đã tạo theo `04-qa/test-data/upload-files.md`.
## Dữ liệu test
- F-05 `fake.jpg` (thực chất `.exe`); Họ tên `Le An`; Email `qa.user01@example.com`; Mật khẩu `Seed#902-ok`.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Chọn F-05, nhập các trường khác, bấm "Lưu" | Hiện lỗi cạnh trường Giấy tờ (nội dung không phải JPG); không hiện "Đã lưu hồ sơ" |
| 2 | Tải lại trang | Hồ sơ không có tệp đính kèm |

## Ghi chú
- Một phần tự động: bước tạo F-05 làm tay; bước upload tự động được. Chỉ kiểm từ chối tệp sai nội dung qua UI thông thường.
