# TC-PROF-040 — Khi đang bị khóa, nhập đúng mật khẩu vẫn không lưu được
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
ACC-01 đang ở trạng thái tạm khóa cập nhật hồ sơ (sau TC-PROF-039; cách tạo trạng thái khóa nhanh: Chờ Q-02) (`04-qa/test-data/accounts.md`).
## Dữ liệu test
- Họ tên `Lê Minh Khoa Năm`; Email `qa.cust01@example.com`; Mật khẩu đúng: `Qa-Seed#2026`
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập Họ tên mới và Mật khẩu đúng | Giá trị hiển thị đúng; trạng thái nút "Lưu" khi khóa: Chờ Q-02 |
| 2 | Bấm "Lưu" (hoặc gọi `PUT /api/profile (giả định)` bằng token ACC-01) | Không lưu, không hiện "Đã lưu hồ sơ"; thông báo khóa và mã HTTP của API: Chờ Q-02 |
| 3 | Tải lại trang | Họ tên vẫn là `Lê Minh Khoa` |

## Ghi chú
Draft (Blocked): Chờ Q-02 (Chặn = Có). Phần khóa chỉ áp dụng cho chức năng cập nhật hồ sơ; các chức năng khác của tài khoản vẫn dùng được: xác nhận khi Q-02 chốt.
