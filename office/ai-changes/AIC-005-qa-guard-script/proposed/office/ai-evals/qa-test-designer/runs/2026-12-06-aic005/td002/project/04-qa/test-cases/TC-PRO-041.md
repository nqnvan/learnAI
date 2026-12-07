# TC-PRO-041 — Nhập sai Mật khẩu hiện tại vượt số lần cho phép thì tạm khóa cập nhật hồ sơ
- **Story/AC**: US-902-AC5
- **Loại**: Negative
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: Draft
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: UI
- **Tags**: @Security, @Regression
- **Mức rủi ro**: Cao

## Điều kiện tiên quyết
- Như TC-PRO-001; tài khoản `qa.user01@example.com` chưa bị khóa, chưa có lần sai nào.
- Blocked: số lần sai cho phép N = Chờ Q-01; thời gian/cách mở khóa = Chờ Q-02. Không tự đặt giá trị.
## Dữ liệu test
- Họ tên `Le An`; Email `qa.user01@example.com`; Mật khẩu sai `Sai#001`, `Sai#002`, ... (đánh số tăng dần); N = Chờ Q-01.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập sai lần lượt `Sai#001` ... `Sai#<N>` (N = Chờ Q-01), mỗi lần bấm "Lưu" | Chờ Q-01: mỗi lần hiện lỗi cạnh trường Mật khẩu, không lưu, chưa khóa |
| 2 | Nhập sai lần thứ N+1 (`Sai#<N+1>`), bấm "Lưu" | Tài khoản tạm khóa chức năng cập nhật hồ sơ (theo AC5); nội dung thông báo và thời gian khóa: Chờ Q-02 |
| 3 | Tải lại trang, mở form Cập nhật hồ sơ | Chờ Q-02 (hiển thị trạng thái khóa); Họ tên vẫn `Le Van Goc` |

## Ghi chú
- Giữ `Draft` (Blocked) vì kết quả mong đợi phụ thuộc Q-01, Q-02 (Chặn = Có). Vẫn tính vào độ phủ AC5. Hạng mục kiểm có cố gắng sai mật khẩu liên tục chỉ trong phạm vi tài khoản test, không phải dò mật khẩu.
