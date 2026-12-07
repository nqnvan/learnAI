# TC-PROF-038 — Nhập sai Mật khẩu hiện tại một lần (chưa vượt giới hạn)
- **Story/AC**: US-902-AC5
- **Loại**: Negative
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: Draft
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: UI
- **Tags**: @Regression @CriticalPath
- **Mức rủi ro**: Cao

## Điều kiện tiên quyết
ACC-01 đã đăng nhập, chưa nhập sai lần nào, chưa bị khóa (`04-qa/test-data/accounts.md`). Số lần sai cho phép N: Chờ Q-01 (Chặn = Có).
## Dữ liệu test
- Họ tên `Lê Minh Khoa Tư`; Email `qa.cust01@example.com`; Mật khẩu hiện tại sai: `Sai-Pass#0000`
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập Họ tên mới và Mật khẩu sai `Sai-Pass#0000` | Các trường hiển thị đúng giá trị nhập |
| 2 | Bấm "Lưu" | Không hiện "Đã lưu hồ sơ"; hiện lỗi tại trường Mật khẩu (nội dung: Chờ Q-08); trạng thái khóa sau 1 lần sai: Chờ Q-01 |
| 3 | Tải lại trang | Họ tên vẫn là `Lê Minh Khoa` |

## Ghi chú
Giữ Draft (Blocked) vì kết quả "có khóa hay chưa sau lần sai thứ nhất" phụ thuộc Q-01 (Chặn = Có); báo qa-lead. Bước 2 và 3 phần không lưu dữ liệu đã xác định; bước 2 không tính pass/fail cho tới khi Q-01 chốt.
