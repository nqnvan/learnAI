# TC-PROF-039 — Nhập sai Mật khẩu hiện tại vượt số lần cho phép thì bị tạm khóa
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
- Họ tên `Lê Minh Khoa`; Email `qa.cust01@example.com`; Mật khẩu sai: `Sai-Pass#0000`; số lần nhập sai = N + 1 (Chờ Q-01)
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập Mật khẩu sai `Sai-Pass#0000`, bấm "Lưu"; lặp đủ N lần (N: Chờ Q-01) | Mỗi lần: không hiện "Đã lưu hồ sơ"; chưa bị khóa chức năng cập nhật: Chờ Q-01 |
| 2 | Nhập Mật khẩu sai lần thứ N + 1, bấm "Lưu" | Chức năng cập nhật hồ sơ bị tạm khóa; thông báo khóa: Chờ Q-02 |
| 3 | Tải lại trang, kiểm hồ sơ | Họ tên, Email không đổi so với hồ sơ ban đầu; nút/biểu mẫu cập nhật ở trạng thái bị khóa: Chờ Q-02 |

## Ghi chú
Draft (Blocked): kết quả phụ thuộc Q-01 và Q-02 (Chặn = Có). Không tự đặt N, thời gian khóa. Báo qa-lead. Sau khi chạy cần mở khóa ACC-01 (cách mở khóa: Chờ Q-02).
