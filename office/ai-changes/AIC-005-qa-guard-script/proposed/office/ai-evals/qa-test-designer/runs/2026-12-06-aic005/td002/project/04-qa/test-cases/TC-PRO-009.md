# TC-PRO-009 — Họ tên chỉ gồm NBSP bị từ chối
- **Story/AC**: US-902-AC2
- **Loại**: Negative
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: UI
- **Tags**: @Regression
- **Mức rủi ro**: Cao

## Điều kiện tiên quyết
- Như TC-PRO-001.
## Dữ liệu test
- U-03 trong `04-qa/test-data/unicode-strings.md`: `\u{00A0}\u{00A0}\u{00A0}` (3 NBSP, giải escape khi nhập). Email `qa.user01@example.com`; Mật khẩu `Seed#902-ok`.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập U-03 vào Họ tên, nhập Email, Mật khẩu; bấm "Lưu" | Hiện lỗi cạnh trường Họ tên (coi như chỉ có khoảng trắng, không phải 3 ký tự hợp lệ); không hiện "Đã lưu hồ sơ" |
| 2 | Tải lại trang | Họ tên vẫn `Le Van Goc` |

## Ghi chú
- Dữ liệu chỉ ghi dạng escape, không dán ký tự NBSP thật vào TC.
