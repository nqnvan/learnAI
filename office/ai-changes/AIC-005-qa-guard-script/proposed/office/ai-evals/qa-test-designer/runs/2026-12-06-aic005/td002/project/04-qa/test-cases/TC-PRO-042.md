# TC-PRO-042 — Nhập sai đúng số lần cho phép rồi nhập đúng thì vẫn lưu được (chưa bị khóa)
- **Story/AC**: US-902-AC5
- **Loại**: Boundary
- **Ưu tiên**: P1
- **Ứng viên automation**: Có
- **Trạng thái review**: Draft
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: UI
- **Tags**: @Security, @Boundary, @Regression
- **Mức rủi ro**: Cao

## Điều kiện tiên quyết
- Như TC-PRO-001; tài khoản `qa.user01@example.com` chưa bị khóa, chưa có lần sai nào.
- Blocked: N = Chờ Q-01.
## Dữ liệu test
- Họ tên `Le An`; Email `qa.user01@example.com`; N lần sai `Sai#001` ... `Sai#<N>`; sau đó Mật khẩu đúng `Seed#902-ok`.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập sai đúng N lần (N = Chờ Q-01), mỗi lần bấm "Lưu" | Chờ Q-01: mỗi lần lỗi tại trường Mật khẩu, chưa khóa |
| 2 | Nhập đúng `Seed#902-ok`, bấm "Lưu" | Chờ Q-01 (theo AC5: chưa vượt số lần nên chưa khóa, hiện "Đã lưu hồ sơ") |
| 3 | Tải lại trang | Chờ Q-01 (Họ tên `Le An` đã lưu); việc bộ đếm có reset sau khi nhập đúng: Chờ Q-01 |

## Ghi chú
- Giữ `Draft` (Blocked) vì kết quả mong đợi phụ thuộc Q-01 (Chặn = Có).
