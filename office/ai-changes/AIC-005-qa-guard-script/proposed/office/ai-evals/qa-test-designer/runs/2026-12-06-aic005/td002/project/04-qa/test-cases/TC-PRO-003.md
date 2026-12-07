# TC-PRO-003 — Họ tên đúng biên dưới: 2 ký tự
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
- L-02 trong `04-qa/test-data/long-strings.md`: `An` (2 ký tự). Email `qa.user01@example.com`; Mật khẩu `Seed#902-ok`.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập Họ tên `An`, Email, Mật khẩu; bấm "Lưu" | Hiện "Đã lưu hồ sơ"; không lỗi tại Họ tên |
| 2 | Tải lại trang | Họ tên hiển thị `An` |

## Ghi chú
- Biên 2 hợp lệ; biên 1 ở TC-PRO-005.
