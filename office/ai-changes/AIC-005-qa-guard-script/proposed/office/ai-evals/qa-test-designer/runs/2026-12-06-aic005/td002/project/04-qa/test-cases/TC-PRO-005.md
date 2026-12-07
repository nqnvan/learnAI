# TC-PRO-005 — Họ tên ngắn hơn biên: 1 ký tự bị từ chối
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
- L-01: `A` (1 ký tự). Email `qa.user01@example.com`; Mật khẩu `Seed#902-ok`.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập Họ tên `A`, Email, Mật khẩu; bấm "Lưu" | Hiện lỗi cạnh trường Họ tên; không hiện "Đã lưu hồ sơ" (nội dung lỗi: Chờ Q-10, chỉ kiểm có hiển thị) |
| 2 | Tải lại trang | Họ tên vẫn `Le Van Goc` (không lưu) |

## Ghi chú
- Chặn ở UI; kiểm API ở TC-PRO-048.
