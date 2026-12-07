# TC-PRO-013 — Họ tên là chuỗi dạng SQL bị từ chối (validation đầu vào cơ bản)
- **Story/AC**: US-902-AC2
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
- Như TC-PRO-001.
## Dữ liệu test
- Họ tên: `An' OR 1=1--`. Email `qa.user01@example.com`; Mật khẩu `Seed#902-ok`.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập Họ tên `An' OR 1=1--`, bấm "Lưu" | Hiện lỗi cạnh trường Họ tên (chứa `=` và `--` ngoài tập ký tự cho phép); không lưu; không có lỗi 500 |
| 2 | Tải lại trang | Họ tên vẫn `Le Van Goc`; hồ sơ của các khách khác không bị ảnh hưởng (tài khoản `qa.user02@example.com` vẫn có Họ tên gốc) |

## Ghi chú
- Một giá trị nhập qua UI; không dò quét/khai thác. Dấu `'` tự nó hợp lệ (TC-PRO-002), lỗi do `=`, `--`.
