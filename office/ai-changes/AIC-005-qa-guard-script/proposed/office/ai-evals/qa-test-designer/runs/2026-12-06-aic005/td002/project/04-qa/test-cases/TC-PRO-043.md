# TC-PRO-043 — Khi đang bị khóa, nhập đúng mật khẩu vẫn không cập nhật được hồ sơ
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
- Tài khoản `qa.user01@example.com` đang ở trạng thái tạm khóa chức năng cập nhật hồ sơ (tạo theo TC-PRO-041).
- Blocked: thời gian/cách mở khóa = Chờ Q-02.
## Dữ liệu test
- Họ tên `Le An`; Email `qa.user01@example.com`; Mật khẩu đúng `Seed#902-ok`.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập Họ tên, Email, Mật khẩu đúng `Seed#902-ok`; bấm "Lưu" | Không hiện "Đã lưu hồ sơ" (chức năng đang khóa theo AC5); nội dung thông báo: Chờ Q-02 |
| 2 | Gọi `PUT /api/profile (giả định)` với token hợp lệ của tài khoản này, body như bước 1 | Không cập nhật hồ sơ; mã HTTP khi khóa: Chờ Q-02 (không được là 200 hay 5xx) |
| 3 | Chờ hết thời gian khóa hoặc mở khóa theo cách do Q-02 chốt, thử lại | Chờ Q-02 |

## Ghi chú
- Giữ `Draft` (Blocked) vì kết quả mong đợi phụ thuộc Q-02 (Chặn = Có).
