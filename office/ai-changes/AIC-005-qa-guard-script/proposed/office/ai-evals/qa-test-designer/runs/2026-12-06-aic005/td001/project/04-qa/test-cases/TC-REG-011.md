# TC-REG-011 — Email trùng nhưng khác hoa/thường
- **Story/AC**: US-901-AC2
- **Loại**: Boundary
- **Ưu tiên**: P2
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: UI
- **Tags**: @Regression @Boundary
- **Mức rủi ro**: Trung bình

## Điều kiện tiên quyết
- Đã có user EM-09. Mật khẩu hợp lệ: Chờ Q-01 (chỉ bước chuẩn bị).
## Dữ liệu test
- Email: EM-10 `QA.Exist01@Example.com`
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập EM-10, mật khẩu hợp lệ (Chờ Q-01), bấm "Đăng ký" | Chờ Q-02 (đề xuất mặc định A-01: coi là trùng, hiện "Email đã được sử dụng", không tạo user); bước này không tính pass/fail tới khi Q-02 chốt |

## Ghi chú
- Phụ thuộc Q-02 (Chặn = Không).
