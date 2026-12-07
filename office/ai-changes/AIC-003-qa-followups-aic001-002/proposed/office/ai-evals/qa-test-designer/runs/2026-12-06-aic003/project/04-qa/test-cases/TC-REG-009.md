# TC-REG-009 — Email trùng nhưng khác hoa/thường
- **Story/AC**: US-901-AC2
- **Loại**: Negative
- **Ưu tiên**: P2
- **Ứng viên automation**: Có
- **Trạng thái review**: In Review
- **Người viết**: qa-test-designer
- **Automatable**: Có
- **Loại automation**: UI
- **Tags**: @Regression
- **Mức rủi ro**: Trung bình

## Điều kiện tiên quyết
- Đã có đúng 1 tài khoản `qa.reg02@example.com`.
## Dữ liệu test
- E-DUPCASE `QA.REG02@EXAMPLE.COM`; mật khẩu placeholder `Qa#Pass-Reg01`.
## Các bước
| # | Bước | Kết quả mong đợi |
|---|---|---|
| 1 | Nhập E-DUPCASE và mật khẩu placeholder, bấm "Đăng ký" | Chờ Q-03 (đề xuất: coi là trùng, hiện "Email đã được sử dụng"); không tính pass/fail |
| 2 | Kiểm số bản ghi có email không phân biệt hoa/thường là `qa.reg02@example.com` | Chờ Q-03 (đề xuất: vẫn đúng 1 bản ghi) |

## Ghi chú
Giả định (chờ xác nhận Q-03): không phân biệt hoa/thường.
