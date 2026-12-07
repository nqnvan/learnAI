# TC-PRO-004 — Họ tên đúng biên trên: 50 ký tự
- **Story/AC**: US-902-AC2
- **Loại**: Boundary
- **Ưu tiên**: P2
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: UI
- **Tags**: @Boundary, @Regression
- **Mức rủi ro**: Trung bình

## Điều kiện tiên quyết
- Như TC-PRO-001.
## Dữ liệu test
- L-03 trong `04-qa/test-data/long-strings.md` (50 ký tự: `ABCDEFGHIJ` x 5). Email `qa.user01@example.com`; Mật khẩu `Seed#902-ok`.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập Họ tên L-03; bấm "Lưu" | Hiện "Đã lưu hồ sơ"; không lỗi tại Họ tên |
| 2 | Tải lại trang | Họ tên hiển thị đủ 50 ký tự, không bị cắt |

## Ghi chú
- Biên 51 ở TC-PRO-006.
