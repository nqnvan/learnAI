# TC-PRO-039 — Nhập sai Mật khẩu hiện tại một lần thì không lưu
- **Story/AC**: US-902-AC1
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
- Như TC-PRO-001; tài khoản `qa.user01@example.com` chưa có lần nhập sai nào trước đó.
## Dữ liệu test
- Họ tên `Le An`; Email `qa.user01@example.com`; Mật khẩu sai `Sai#001`.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập Họ tên, Email hợp lệ, Mật khẩu `Sai#001`; bấm "Lưu" | Hiện lỗi cạnh trường Mật khẩu hiện tại; không hiện "Đã lưu hồ sơ" (nội dung lỗi: Chờ Q-10) |
| 2 | Tải lại trang | Họ tên vẫn `Le Van Goc`, Email vẫn `goc@example.com` |

## Ghi chú
- TC này chỉ kiểm không lưu khi sai mật khẩu; không khẳng định trạng thái khóa (thuộc TC-PRO-041/042, chờ Q-01).
