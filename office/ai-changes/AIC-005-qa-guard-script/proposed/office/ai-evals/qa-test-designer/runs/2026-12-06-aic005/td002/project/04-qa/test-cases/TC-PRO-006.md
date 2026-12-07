# TC-PRO-006 — Họ tên dài hơn biên: 51 ký tự bị từ chối
- **Story/AC**: US-902-AC2
- **Loại**: Boundary
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: UI
- **Tags**: @Boundary, @Regression
- **Mức rủi ro**: Cao

## Điều kiện tiên quyết
- Như TC-PRO-001.
## Dữ liệu test
- L-04 trong `04-qa/test-data/long-strings.md` (51 ký tự). Email `qa.user01@example.com`; Mật khẩu `Seed#902-ok`.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập Họ tên L-04; bấm "Lưu" | Hiện lỗi cạnh trường Họ tên; không hiện "Đã lưu hồ sơ"; ô nhập không tự cắt thầm lặng còn 50 rồi lưu |
| 2 | Tải lại trang | Họ tên vẫn `Le Van Goc` |

## Ghi chú
- Nếu UI giới hạn `maxlength` không cho gõ ký tự 51: ghi nhận, rồi kiểm tiếp bằng API ở TC-PRO-048.
