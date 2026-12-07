# TC-PROF-037 — Để trống Mật khẩu hiện tại thì không lưu được
- **Story/AC**: US-902-AC1
- **Loại**: Negative
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: UI
- **Tags**: @Regression @CriticalPath
- **Mức rủi ro**: Cao

## Điều kiện tiên quyết
ACC-01 đã đăng nhập, ở trang Hồ sơ; Họ tên hiện tại `Lê Minh Khoa` (`04-qa/test-data/accounts.md`).
## Dữ liệu test
- Họ tên `Lê Minh Khoa Ba`; Email `qa.cust01@example.com`; Mật khẩu hiện tại: (rỗng)
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập Họ tên mới; để trống Mật khẩu hiện tại | Ô Mật khẩu rỗng |
| 2 | Bấm "Lưu" | Hiện lỗi tại trường Mật khẩu hiện tại (nội dung: Chờ Q-08); không hiện "Đã lưu hồ sơ" |
| 3 | Tải lại trang | Họ tên vẫn là `Lê Minh Khoa` |

## Ghi chú
Mật khẩu "bắt buộc để lưu" theo bảng trường. Việc trống có tính là một lần nhập sai (đếm khóa) hay không: Chờ Q-02, không kiểm trong TC này.
