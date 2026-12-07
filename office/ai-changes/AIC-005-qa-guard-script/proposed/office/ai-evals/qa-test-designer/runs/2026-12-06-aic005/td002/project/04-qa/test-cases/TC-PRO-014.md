# TC-PRO-014 — Họ tên chứa chữ số
- **Story/AC**: US-902-AC2
- **Loại**: Negative
- **Ưu tiên**: P3
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: UI
- **Tags**: @Regression
- **Mức rủi ro**: Thấp

## Điều kiện tiên quyết
- Như TC-PRO-001.
## Dữ liệu test
- Họ tên: `An123`. Email `qa.user01@example.com`; Mật khẩu `Seed#902-ok`.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập Họ tên `An123`, bấm "Lưu" | Chờ Q-07 (đề xuất A-07: hiện lỗi cạnh trường Họ tên, không lưu vì chữ số ngoài tập cho phép); bước không tính pass/fail tới khi Q-07 chốt |
| 2 | Tải lại trang | Chờ Q-07 (đề xuất: Họ tên vẫn `Le Van Goc`) |

## Ghi chú
- Q-07 Chặn = Không; TC vẫn In Review.
