# TC-REG-018 — Ô Mật khẩu che ký tự khi nhập
- **Story/AC**: US-901-AC4
- **Loại**: UI
- **Ưu tiên**: P2
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: UI
- **Tags**: @Regression @Security
- **Mức rủi ro**: Trung bình

## Điều kiện tiên quyết
- Trang Đăng ký mở.
## Dữ liệu test
- Mật khẩu placeholder `Qa#Pass-Reg01`.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Kiểm thuộc tính của ô Mật khẩu (DevTools) | `type="password"` |
| 2 | Gõ `Qa#Pass-Reg01` vào ô | Ô hiển thị 13 ký tự che (dấu chấm), không hiển thị chữ rõ |

## Ghi chú
Nút hiện/ẩn mật khẩu không có trong story: không kiểm. Chỉ kiểm hiển thị, không có payload tấn công.
